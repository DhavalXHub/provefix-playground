const { isOverdue } = require("../src/invoice");

describe("issue-24: overdue logic on due date", () => {
  test("invoice is not overdue on its due date", () => {
    expect(isOverdue("2026-11-30", "2026-11-30")).toBe(false);
  });
});
