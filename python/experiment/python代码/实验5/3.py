import re

text = "这个傻逼游戏真垃圾，傻逼策划。"
sensitive = ['傻逼', '垃圾']

pattern = '|'.join(sensitive)          # '傻逼|垃圾'
result = re.sub(pattern, '***', text)
print(result)
# 这个***游戏真***，***策划。