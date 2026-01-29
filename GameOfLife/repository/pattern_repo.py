from GameOfLife.domain.pattern import Pattern


class PatternRepo:
    """
    Loads patterns from a read-only text file.
    """

    def __init__(self, filename):
        """
        filename: path to patterns.txt
        """
        self._filename = filename
        self._patterns = {}  # name -> Pattern

    def load(self):
        """
        Load patterns from file into memory.
        File format:
          name width height
          <height lines>
          (blank line)
        """
        self._patterns = {}

        f = open(self._filename, "r")
        lines = f.read().splitlines()
        f.close()

        i = 0
        while i < len(lines):
            line = lines[i].strip()
            if line == "":
                i += 1
                continue

            parts = line.split()
            if len(parts) != 3:
                raise ValueError("Invalid pattern header: " + line)

            name = parts[0]
            w = int(parts[1])
            h = int(parts[2])

            rows = []
            j = 0
            while j < h:
                i += 1
                if i >= len(lines):
                    raise ValueError("Pattern rows missing for: " + name)
                row = lines[i].rstrip("\n")
                if len(row) != w:
                    raise ValueError("Invalid row length for: " + name)
                rows.append(row)
                j += 1

            p = Pattern(name, w, h, rows)
            self._patterns[name] = p
            i += 1

    def get(self, name):
        """
        Return Pattern by name, or None if not found.
        """
        if name in self._patterns:
            return self._patterns[name]
        return None

    def names(self):
        """
        Return list of available pattern names.
        """
        return list(self._patterns.keys())
