import assert from "node:assert/strict";
import { test } from "node:test";

import { byName } from "../src/stops.js";

test("byName does not mutate the original array", () => {
  const stops = [{ name: "Kiel" }, { name: "Bonn" }];
  byName(stops);
  // The original array should still be in its original order
  assert.deepEqual(stops.map((s) => s.name), ["Kiel", "Bonn"]);
});
