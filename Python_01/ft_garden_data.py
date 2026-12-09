#!/usr/bin/env python3

class Plant:
    name: str
    height: str
    age: str

    def show(self) -> None:
        print (self.name, ":", self.Height, "cm,", self.Age, "days old")

def main() -> None:
    rose = Plant()
    rose.name = "Rose"
    rose.Height = "25"
    rose.Age = "30"

    rose.show()

if __name__ == "__main__":
    main()