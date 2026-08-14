from collections import deque


queue = deque()

queue.append("Оля")
queue.append("Іван")
queue.append("Марія")
queue.append("Петро")

print("Перший у черзі:", queue[0])

while queue:
    print("Обслуговуємо:", queue.popleft())
    if queue:
        print("Зараз перший:", queue[0])
    else:
        print("Черга порожня")


#завдання два

def check_brackets(s):
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}
    for char in s:
        if char in '({[':
            stack.append(char)
        elif char in ')}]':
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()
    return len(stack) == 0

print(check_brackets("()"))
print(check_brackets("()[]{}"))
print(check_brackets("(]"))
print(check_brackets("([)]"))
print(check_brackets("{[]}"))
print(check_brackets("((()))"))
print(check_brackets("((())"))
print(check_brackets(""))