class SettingsRepository:
    """
    Reads game settings from file.
    """

    def __init__(self, filename):
        self._filename = filename

    def load(self):
        """
        Reads N and number of apples from file.
        Format:
        N=7
        apples=10
        :return: (N, apples)
        """
        f = open(self._filename, "r")
        lines = f.readlines()
        f.close()

        n = None
        apples = None

        for line in lines:
            line = line.strip()
            if line.startswith("N="):
                n = int(line[2:])
            if line.startswith("apples="):
                apples = int(line[7:])

        if n is None or apples is None:
            raise ValueError("Invalid settings file")

        return n, apples
