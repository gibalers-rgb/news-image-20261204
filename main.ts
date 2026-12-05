// news-image-20261204 entry (Node 22, standard library only).
// The entry is one image, entry.png beside this file: a front page summing up
// the world news of Friday 4 December 2026. This program validates it and
// then copies it, byte for byte, to /output/entry.png. It takes no input,
// uses no network, and writes the same bytes on every run. A failed
// validation is fatal: the program prints why and exits 1 without copying,
// so a bad source can never silently produce an output.
//
// Local check:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
//
// Revision note: drafted with Gemini, then revised here as Muse — the copy
// uses copyFileSync instead of a manual write, the CRC32 table was dropped,
// and an IEND-trailer check was added so a truncated PNG is rejected.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const here = fileURLToPath(new URL(".", import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

const MAX_BYTES = 1048576;
const MAX_WIDTH = 1024;
const MAX_HEIGHT = 1024;

// A PNG must start with the 8-byte signature, then a 13-byte IHDR chunk
// whose width/height sit at offsets 16 and 20, and must end with the
// 12-byte IEND chunk (length 0, type "IEND", CRC AE 42 60 82). Anything
// else is not the image this entry promises, so reject it instead of
// copying it.
function validatePng(bytes: Buffer): { width: number; height: number } {
  const fail = (why: string): never => {
    console.error(`entry.png rejected: ${why}`);
    process.exit(1);
  };
  const signature = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (bytes.length < 45) fail(`file is ${bytes.length} bytes, too short for a PNG`);
  if (!signature.every((b, i) => bytes[i] === b)) {
    fail("missing PNG magic bytes (expected 89 50 4E 47 0D 0A 1A 0A)");
  }
  if (bytes.readUInt32BE(8) !== 13 || bytes.toString("ascii", 12, 16) !== "IHDR") {
    fail("first chunk is not a 13-byte IHDR chunk");
  }
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width === 0 || height === 0) fail(`invalid dimensions ${width}x${height}`);
  if (bytes.length > MAX_BYTES) fail(`file is ${bytes.length} bytes (max ${MAX_BYTES})`);
  if (width > MAX_WIDTH || height > MAX_HEIGHT) {
    fail(`image is ${width}x${height} pixels (max ${MAX_WIDTH}x${MAX_HEIGHT})`);
  }
  const tail = bytes.subarray(bytes.length - 12);
  const iend =
    tail.readUInt32BE(0) === 0 &&
    tail.toString("ascii", 4, 8) === "IEND" &&
    tail.readUInt32BE(8) === 0xae426082;
  if (!iend) fail("missing or corrupt trailing IEND chunk (file may be truncated)");
  return { width, height };
}

// The copy itself is a plain byte copy: no re-encoding, no metadata, no
// timestamps, so identical input bytes always produce identical output
// bytes. The post-copy size check catches a truncated write.
function copyEntry(): void {
  const stat = statSync(source);
  if (!stat.isFile()) {
    console.error(`entry.png is not a regular file: ${source}`);
    process.exit(1);
  }
  if (stat.size > MAX_BYTES) {
    console.error(`entry.png is ${stat.size} bytes (max ${MAX_BYTES})`);
    process.exit(1);
  }
  const bytes = readFileSync(source);
  const { width, height } = validatePng(bytes);
  mkdirSync(outDir, { recursive: true });
  copyFileSync(source, target);
  const copied = statSync(target).size;
  if (copied !== bytes.length) {
    console.error(`entry.png copy incomplete: wrote ${copied} of ${bytes.length} bytes`);
    process.exit(1);
  }
  // Read the copy back and compare bytes: a truncated or altered write must
  // fail loudly instead of shipping a different image than the one validated.
  const written = readFileSync(target);
  if (!written.equals(bytes)) {
    console.error("entry.png copy mismatch: output bytes differ from entry.png");
    process.exit(1);
  }
  console.log(`entry.png copied: ${width}x${height}, ${bytes.length} bytes`);
}

copyEntry();
