const http = require("node:http");
const fs = require("node:fs");
const path = require("node:path");

const ROOT_DIR = path.resolve(__dirname);
const DESIGN_DIR = path.join(ROOT_DIR, "design");
const START_PORT = Number(process.env.PORT) || 3000;
const MAX_PORT_TRIES = 10;

const MIME_TYPES = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".md": "text/markdown; charset=utf-8"
};

/**
 * Resolves a request URL safely within the project directory,
 * defaulting root requests to the Week 1 Homepage blueprint.
 */
function resolveRequestPath(urlPath) {
  let cleanPath;
  try {
    cleanPath = decodeURIComponent((urlPath || "/").split("?")[0]);
  } catch {
    return null;
  }
  if (cleanPath === "/" || cleanPath === "/design" || cleanPath === "/design/") {
    return path.join(DESIGN_DIR, "index.html");
  }

  // Serve root-relative design assets (e.g. /styles.css, /script.js) or /docs/*, /design/*
  const directCandidate = path.resolve(ROOT_DIR, "." + cleanPath);
  if (directCandidate.startsWith(ROOT_DIR + path.sep) && fs.existsSync(directCandidate) && fs.statSync(directCandidate).isFile()) {
    return directCandidate;
  }

  const designCandidate = path.resolve(DESIGN_DIR, "." + cleanPath);
  if (designCandidate.startsWith(DESIGN_DIR + path.sep) && fs.existsSync(designCandidate) && fs.statSync(designCandidate).isFile()) {
    return designCandidate;
  }

  return null;
}

function createAppServer() {
  return http.createServer((req, res) => {
    const filePath = resolveRequestPath(req.url);
    if (!filePath) {
      res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
      res.end("Not Found");
      return;
    }

    const ext = path.extname(filePath).toLowerCase();
    const contentType = MIME_TYPES[ext] || "application/octet-stream";

    fs.readFile(filePath, (err, content) => {
      if (err) {
        res.writeHead(500, { "Content-Type": "text/plain; charset=utf-8" });
        res.end("Internal Server Error");
        return;
      }
      res.writeHead(200, { "Content-Type": contentType });
      res.end(content);
    });
  });
}

function listenWithFallback(port, attemptsLeft) {
  const server = createAppServer();
  server.once("error", (err) => {
    if (err.code === "EADDRINUSE" && attemptsLeft > 0) {
      listenWithFallback(port + 1, attemptsLeft - 1);
      return;
    }
    console.error("Failed to start server:", err.message);
    process.exit(1);
  });

  server.listen(port, "127.0.0.1", () => {
    console.log(`Task Project server running at http://localhost:${port}/`);
  });
}

listenWithFallback(START_PORT, MAX_PORT_TRIES);
