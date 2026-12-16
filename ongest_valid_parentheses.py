def longest_valid_parentheses(s: str) -> int:
    stack = [-1]  # position before a valid run
    longest = 0

    for i, ch in enumerate(s):
        if ch == "(":
            stack.append(i)
        else:
            stack.pop()
            if not stack:
                stack.append(i)  # unmatched ')'
            else:
                longest = max(longest, i - stack[-1])

    return longest


print(longest_valid_parentheses("(()"))     # 2
print(longest_valid_parentheses(")()())"))  # 4
print(longest_valid_parentheses(""))        # 0
