class NestedIterator:
    def __init__(self, nestedList: List[NestedInteger]):
        self.realList = []
        self.i = 0
        self.dfs(nestedList)

    def dfs(self, nestedList):
        for num in nestedList:
            if num.isInteger():
                self.realList.append(num.getInteger())
            else:
                self.dfs(num.getList())
    def next(self) -> int:
        val = self.realList[self.i]
        self.i += 1
        return val

    def hasNext(self) -> bool:
        return self.i < len(self.realList)
