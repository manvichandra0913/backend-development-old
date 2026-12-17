const express = require("express");

const app = express();
const PORT = process.env.PORT || 3000;

app.use(express.json());

// A small middleware that logs each incoming request.
app.use((req, res, next) => {
  console.log(new Date().toISOString(), req.method, req.url);
  next();
});

app.get("/", (req, res) => {
  res.send("Express server is running.");
});

app.get("/about", (req, res) => {
  res.json({ application: "Backend Development Practical", topic: "Express routing" });
});

app.get("/users/:id", (req, res) => {
  res.json({ userId: req.params.id });
});

app.get("/search", (req, res) => {
  res.json({ searchTerm: req.query.q || "" });
});

app.post("/echo", (req, res) => {
  res.status(200).json({
    message: "Request received",
    receivedData: req.body
  });
});

app.use((req, res) => {
  res.status(404).json({ error: "Route not found" });
});

app.listen(PORT, () => {
  console.log(`Server listening at http://localhost:${PORT}`);
});
