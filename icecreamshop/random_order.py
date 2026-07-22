import random as rd
from list import containers, flavors, topping

def rd_order():
    random_container = rd.choice(list(containers.keys()))
    random_flavor = rd.choice(list(flavors.keys()))
    random_topping = rd.choice(list(topping.keys()))

    order = {
        "container": {
            "name": random_container,
            "emoji": containers[random_container]
        },
        "flavor": {
            "name": random_flavor,
            "emoji": flavors[random_flavor]
        },
        "topping": {
            "name": random_topping,
            "emoji": topping[random_topping]
        }
    }
    return order