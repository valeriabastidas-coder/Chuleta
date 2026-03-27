import json

name = input('what is your name ?')
clan = input('what is your clan ?')

route = './data/coders.json'

with open(route , 'w', newline='', encoding='utf-8') as fileCoders:
    json.dump({ 'name': name, 'clan': clan }, fileCoders, indent=4)

