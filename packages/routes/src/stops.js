/**
 * Reads one line of a route file, such as `Kiel;12;yes`.
 *
 * @param {string} line the name, the number of parcels and whether the stop has a loading bay
 * @returns {{ name: string, parcels: number | null, bay: boolean }} parcels is null only when the number is missing
 */
export function parseStop(line) {
  const [name, parcels, bay] = line.split(";").map((part) => part.trim());
  return { name, parcels: parcels === "" ? null : Number(parcels), bay: bay === "yes" };
}

/**
 * Returns the stops in the order of their names. The list that is passed in stays as it is.
 *
 * @param {{ name: string }[]} stops
 */
export function byName(stops) {
  return stops.sort((a, b) => a.name.localeCompare(b.name));
}

/**
 * Counts the parcels of all stops. A stop without a number counts as 0.
 *
 * @param {{ parcels: number | null }[]} stops
 */
export function totalParcels(stops) {
  return stops.reduce((sum, stop) => sum + (stop.parcels ?? 0), 0);
}
