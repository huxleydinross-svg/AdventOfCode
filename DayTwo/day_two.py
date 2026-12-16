<<<<<<< HEAD
import os

# make dimensions, fix repeated recursion

class Map:
    def __init__(self):
        os.system("cls")
        with open("DayTwo/data.txt", "r") as file:
            data = file.readlines()
            file.close()


        self.rooms = {}

        for i in range(43, 1549, 43):
            id, recursive, mundane = self.unpack_room(data = data[i-43:i-2])
            self.rooms[id] = {"recursive":recursive, "mundane":mundane}

    def get_data_dimensions(self, data):
        i = 2
        row = ""
        while row != "\n":
            row = data[i]
            i += 1
        print(i-2)

    def unpack_room(self, data:list[str]) -> tuple[str,list,list]:
        id: str = data[0][6]
        recursive: list = [row.replace("\n","") for row in data[2:21]]
        mundane: list = [row.replace("\n","") for row in data[22:41]]
        return (id, recursive, mundane)

    def expand_room(self, recursive_map:list, recursive:bool = False):
        deployed = []
        for row in recursive_map:

            for id in row:
                deployed.append(self.rooms[id]["recursive" if recursive else "mundane"])
        return deployed



if __name__ == "__main__":
    m = Map()
    recursive_map = m.rooms["T"]["recursive"]
    for _ in range(8):
        recursive_map = m.expand_room(recursive_map, recursive=True)
    print(recursive_map)
=======
import os

# make dimensions, fix repeated recursion

class Map:
    def __init__(self):
        os.system("cls")
        with open("DayTwo/data.txt", "r") as file:
            data = file.readlines()
            file.close()


        self.rooms = {}

        for i in range(43, 1549, 43):
            id, recursive, mundane = self.unpack_room(data = data[i-43:i-2])
            self.rooms[id] = {"recursive":recursive, "mundane":mundane}

    def get_data_dimensions(self, data):
        i = 2
        row = ""
        while row != "\n":
            row = data[i]
            i += 1
        print(i-2)

    def unpack_room(self, data:list[str]) -> tuple[str,list,list]:
        id: str = data[0][6]
        recursive: list = [row.replace("\n","") for row in data[2:21]]
        mundane: list = [row.replace("\n","") for row in data[22:41]]
        return (id, recursive, mundane)

    def expand_room(self, recursive_map:list, recursive:bool = False):
        deployed = []
        for row in recursive_map:

            for id in row:
                deployed.append(self.rooms[id]["recursive" if recursive else "mundane"])
        return deployed



if __name__ == "__main__":
    m = Map()
    recursive_map = m.rooms["T"]["recursive"]
    for _ in range(8):
        recursive_map = m.expand_room(recursive_map, recursive=True)
    print(recursive_map)
>>>>>>> 2c647cfbc9aaff7d5a4b4c7183aa72541aaeb107
