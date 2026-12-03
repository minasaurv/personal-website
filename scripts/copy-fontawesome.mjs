import { cp, mkdir } from "node:fs/promises";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const projectRoot = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const source = resolve(
  projectRoot,
  "node_modules",
  "@fortawesome",
  "fontawesome-free",
);
const destination = resolve(projectRoot, "static", "vendor", "fontawesome");

await mkdir(destination, { recursive: true });
await cp(resolve(source, "css"), resolve(destination, "css"), {
  recursive: true,
});
await cp(resolve(source, "webfonts"), resolve(destination, "webfonts"), {
  recursive: true,
});
