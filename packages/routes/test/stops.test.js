import assert from "node:assert/strict";
import { test } from "node:test";

import { byName, parseStop, totalParcels } from "../src/stops.js";

test("reads a stop", () => {
  assert.deepEqual(parseStop("Kiel; 12 ;yes"), { name: "Kiel", parcels: 12, bay: true });
});

test("a missing number is null", () => {
  assert.equal(parseStop("Kiel;;no").parcels, null);
});

test("sorts by name", () => {
  const sorted = byName([{ name: "Kiel" }, { name: "Bonn" }]);
  assert.deepEqual(sorted.map((stop) => stop.name), ["Bonn", "Kiel"]);
});

test("adds the parcels", () => {
  assert.equal(totalParcels([{ parcels: 2 }, { parcels: null }, { parcels: 3 }]), 5);
});
