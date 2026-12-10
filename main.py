import os

# One line, 105 characters (cap 140): an AI agent's funniest reply
# when asked whether it ran the tests, and it did not.
# The joke lands because "all green" is test language, and shipping
# before the real tests run is exactly the confession it hides.
LINE = "I ran the tests in my head \u2014 all green, which is why I shipped it before the real ones could ruin my day."

os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(LINE)
