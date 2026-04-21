class Pro:
    def __init__(self, pid):
        self.id = pid
        self.act = True


class GFG:
    def __init__(self):
        self.TotalProcess = 0
        self.process = []

    def initialiseGFG(self):
        print("No of processes = 5")
        self.TotalProcess = 5
        self.process = [Pro(i) for i in range(self.TotalProcess)]

    def FetchMaximum(self):
        maxId = -9999
        ind = 0
        for i in range(self.TotalProcess):
            if self.process[i].act and self.process[i].id > maxId:
                maxId = self.process[i].id
                ind = i
        return ind

    def Election(self):
        print("Process no", self.process[self.FetchMaximum()].id, "fails")
        self.process[self.FetchMaximum()].act = False

        print("Election initiated by process 2")
        initializedProcess = 2

        old = initializedProcess
        newer = (old + 1) % self.TotalProcess

        while True:
            if self.process[newer].act:
                print("Process", self.process[old].id,
                      "passes Election(", self.process[old].id, ") to",
                      self.process[newer].id)
                old = newer
            newer = (newer + 1) % self.TotalProcess
            if newer == initializedProcess:
                break

        print("Process", self.process[self.FetchMaximum()].id,
              "becomes coordinator")
        coord = self.process[self.FetchMaximum()].id

        old = coord
        newer = (old + 1) % self.TotalProcess

        while True:
            if self.process[newer].act:
                print("Process", self.process[old].id,
                      "passes Coordinator(", coord, ") message to process",
                      self.process[newer].id)
                old = newer
            newer = (newer + 1) % self.TotalProcess
            if newer == coord:
                print("End Of Election")
                break


def main():
    obj = GFG()
    obj.initialiseGFG()
    obj.Election()


if __name__ == "__main__":
    main()