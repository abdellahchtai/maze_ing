class Path42Error(Exception):

    """
    Class Path42Error to custom the error
    for space ths is not enough to hold 42 pattern
    """
    pass


class Cell:

    """
    Class for creating independant Cell
    """

    def __init__(self) -> None:

        """
        Constroctur to initiliaze the walls of the Cell as close (True) and
        not visited (False)
        """

        self.north = True
        self.east = True
        self.south = True
        self.west = True
        self.visited = False
        self.path_42 = False
        self.seen = False
        self.parent = None
