/** Returns the stamp values from the smallest to the largest, each one once. The list that is passed in stays as it is. */
export function sortedValues(values: readonly number[]): number[] {
  return [...new Set(values)].sort((a, b) => a - b);
}

/** Returns the largest stamp that is not worth more than `cents`, or undefined when every stamp is worth more. */
export function largestUpTo(values: readonly number[], cents: number): number | undefined {
  const small = values.filter((value) => value <= cents);
  return small.length === 0 ? undefined : Math.max(...small);
}
