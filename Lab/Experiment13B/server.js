const express = require("express");
const fs = require("node:fs/promises");
const path = require("node:path");

const app = express();
const PORT = process.env.PORT || 3000;
const DATA_FILE = path.join(__dirname, "tasks.json");

app.use(express.json());

async function readTasks() {
  try {
    return JSON.parse(await fs.readFile(DATA_FILE, "utf8"));
  } catch (error) {
    if (error.code === "ENOENT") return [];
    throw error;
  }
}

async function writeTasks(tasks) {
  await fs.writeFile(DATA_FILE, JSON.stringify(tasks, null, 2));
}

app.get("/", (req, res) => {
  res.json({ name: "Task REST API", endpoints: ["/api/tasks"] });
});

app.get("/api/tasks", async (req, res, next) => {
  try {
    res.json(await readTasks());
  } catch (error) {
    next(error);
  }
});

app.get("/api/tasks/:id", async (req, res, next) => {
  try {
    const tasks = await readTasks();
    const task = tasks.find(item => item.id === req.params.id);
    if (!task) return res.status(404).json({ error: "Task not found" });
    res.json(task);
  } catch (error) {
    next(error);
  }
});

app.post("/api/tasks", async (req, res, next) => {
  try {
    const title = typeof req.body.title === "string" ? req.body.title.trim() : "";
    if (!title) return res.status(400).json({ error: "A non-empty title is required" });

    const tasks = await readTasks();
    const task = {
      id: String(Date.now()),
      title,
      completed: Boolean(req.body.completed)
    };
    tasks.push(task);
    await writeTasks(tasks);
    res.status(201).json(task);
  } catch (error) {
    next(error);
  }
});

app.put("/api/tasks/:id", async (req, res, next) => {
  try {
    const tasks = await readTasks();
    const index = tasks.findIndex(item => item.id === req.params.id);
    if (index === -1) return res.status(404).json({ error: "Task not found" });

    const current = tasks[index];
    const title = req.body.title === undefined ? current.title : String(req.body.title).trim();
    if (!title) return res.status(400).json({ error: "Title cannot be empty" });

    tasks[index] = {
      ...current,
      title,
      completed: req.body.completed === undefined ? current.completed : Boolean(req.body.completed)
    };
    await writeTasks(tasks);
    res.json(tasks[index]);
  } catch (error) {
    next(error);
  }
});

app.delete("/api/tasks/:id", async (req, res, next) => {
  try {
    const tasks = await readTasks();
    const remaining = tasks.filter(item => item.id !== req.params.id);
    if (remaining.length === tasks.length) {
      return res.status(404).json({ error: "Task not found" });
    }
    await writeTasks(remaining);
    res.status(204).end();
  } catch (error) {
    next(error);
  }
});

app.use((error, req, res, next) => {
  console.error(error);
  res.status(500).json({ error: "Internal server error" });
});

app.listen(PORT, () => console.log(`Task API running at http://localhost:${PORT}`));
