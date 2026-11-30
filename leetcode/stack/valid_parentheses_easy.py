"""
Given a string s containing just the characters '(', ')', '{', '}', '[' and ']',
determine if the input string is valid.

An input string is valid if:

Open brackets must be closed by the same type of brackets.
Open brackets must be closed in the correct order.
Every close bracket has a corresponding open bracket of the same type.


Example 1:
Input: s = "()"
Output: true

Example 2:
Input: s = "()[]{}"
Output: true

Example 3:
Input: s = "(]"
Output: false

Example 4:
Input: s = "([])"
Output: true

Example 5:
Input: s = "([)]"
Output: false


Constraints:
1 <= s.length <= 104
s consists of parentheses only '()[]{}'.
"""


def isValid(s: str) -> bool:
    size = len(s)
    if size % 2 != 0:
        return False

    stack = []
    for element in s:
        if len(stack) == 0:
            stack.append(element)
        else:
            if stack[-1] == '(' and element == ')':
                stack.pop(-1)
                continue
            elif stack[-1] == '[' and element == ']':
                stack.pop(-1)
                continue
            elif stack[-1] == '{' and element == '}':
                stack.pop(-1)
                continue
            else:
                stack.append(element)
    if len(stack) > 0:
        return False
    return True



if __name__ == '__main__':
    s = "()"
    result = isValid(s)
    print(f"s = {s}, result = {result}")

    s = "()[]{}"
    result = isValid(s)
    print(f"s = {s}, result = {result}")

    s = "(]"
    result = isValid(s)
    print(f"s = {s}, result = {result}")

    s = "([])"
    result = isValid(s)
    print(f"s = {s}, result = {result}")

    s = "([)]"
    result = isValid(s)
    print(f"s = {s}, result = {result}")
