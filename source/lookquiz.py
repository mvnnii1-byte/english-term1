import re
h = open('out/quiz.html', encoding='utf-8').read()
i = h.find('questions you have not answered')
print(repr(h[max(0, i - 400):i + 140]))
