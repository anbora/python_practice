import json

import ijson

json_sample= {
  "users" : [{
    "id" : "user.id",
    "operations" : [{
      "op" : "replace",
      "field" : "state",
      "value" : {
        "current" : "ACTIVE",
        "prev": "ADDED",
        "timestamp" :123
      }
    }]
  }],
  "scope": {
    "company": "cname"
  }
}

json_new= {
  "earth": {
    "europe": [
      {"name": "Paris", "type": "city", "info": { ... }},
      {"name": "Thames", "type": "river", "info": { ... }}
    ],
    "america": [
      {"name": "Texas", "type": "state", "info": { ... }}
    ]
  }
}

dict_new= json.dumps(json_new)
dict_json = json.loads(dict_new)
print(type(dict_json))

obj = ijson.items(dict_new, 'earth.europe.item')
cities = (o for o in obj if o['type'] == 'city')
for city in cities:
    print(city)








