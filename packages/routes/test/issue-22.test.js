import assert from "node:assert/strict";
import { test } from "node:test";

import { parseStop } from "../src/stops.js";

test("parses a stop with zero parcels correctly", () => {
  const stop = parseStop("Kiel;0;no");
  assert.equal(stop.parcels, 0);
});
