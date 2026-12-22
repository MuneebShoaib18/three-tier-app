const express = require("express");
const { Pool } = require("pg");

// Pool reads PGHOST, PGUSER, PGPASSWORD and PGDATABASE from the environment.
const pool = new Pool();
const app = express();
app.use(express.json());

// Send errors from async handlers to the error middleware below.
const wrap = (fn) => (req, res, next) => fn(req, res).catch(next);

app.get("/api/health", async (req, res) => {
  try {
    await pool.query("SELECT 1");
    res.json({ status: "ok", database: "connected" });
  } catch (err) {
    res.status(503).json({ status: "error", database: "unreachable" });
  }
});

app.get("/api/tasks", wrap(async (req, res) => {
  const { rows } = await pool.query("SELECT id, title, done FROM tasks ORDER BY id");
  res.json(rows);
}));

app.post("/api/tasks", wrap(async (req, res) => {
  const title = String(req.body.title || "").trim();
  if (!title || title.length > 200) {
    return res.status(400).json({ error: "title must be 1 to 200 characters" });
  }
  const { rows } = await pool.query(
    "INSERT INTO tasks (title) VALUES ($1) RETURNING id, title, done", [title]);
  res.status(201).json(rows[0]);
}));

app.patch("/api/tasks/:id", wrap(async (req, res) => {
  const { rows } = await pool.query(
    "UPDATE tasks SET done = NOT done WHERE id = $1 RETURNING id, title, done",
    [req.params.id]);
  if (!rows.length) return res.status(404).json({ error: "not found" });
  res.json(rows[0]);
}));

app.delete("/api/tasks/:id", wrap(async (req, res) => {
  await pool.query("DELETE FROM tasks WHERE id = $1", [req.params.id]);
  res.status(204).end();
}));

app.use((err, req, res, next) => {
  console.error(err.message);
  res.status(500).json({ error: "internal error" });
});

const port = process.env.PORT || 5000;
app.listen(port, () => console.log("Backend listening on port " + port));
