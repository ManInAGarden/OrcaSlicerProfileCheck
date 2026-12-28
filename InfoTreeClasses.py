
import os
import json

class InfoTreeNode:

    @property 
    def parent(self):
        return self._parent

    @property
    def children(self):
        return self._children

    @property
    def is_root(self):
        return self._parent is None
    
    def __init__(self, parent):
        self._parent = parent
        self._children = []

    def add_child(self, c):
        t = type(c)
        assert issubclass(t, InfoTreeNode)
        c._parent = self
        self._children.append(c)

class InfoTreeDirNode(InfoTreeNode):
    @property
    def file_path(self):
        return self._filepath

    @property
    def text(self):
        if self._filepath.endswith("\\"):
            fp = self._filepath[0:-1]
        else:
            fp = self._filepath
        (beg, rest) = os.path.split(fp)
        return rest
    
    def __init__(self, parent, filepath : str):
        super().__init__(parent)

        self._filepath = filepath.replace("/", os.path.sep)
        if not self._filepath.endswith(os.path.sep):
            self._filepath = self._filepath + os.path.sep

        files = os.listdir(self._filepath)
    
        for file in files:
            currf = self._filepath + file

            if os.path.isdir(currf):
                node = InfoTreeDirNode(self, currf)
            else:
                node = InfoTreeFileNode(self, currf)

            self._children.append(node)



class InfoTreeFileNode(InfoTreeNode):
    
    @property
    def filepath(self):
        return self._filepath

    @property
    def text(self):
        fname = os.path.basename(self._filepath)
        if not self._haserror:
            return fname
        else:
            return "File '{}' has json decode error".format(fname)

    
    def __init__(self, parent, filepath: str):
        super().__init__(parent)
        self._haserror = False
        self._filepath = filepath

        if self.filepath.endswith(".json"):
            try:
                with open(self._filepath, "r") as f:
                    data = json.load(f)

                for k, v in data.items():
                    node = InfoTreeValueNode(self, k, v)
                    self._children.append(node)

            except json.JSONDecodeError:
                self._haserror = True

class InfoTreeValueNode(InfoTreeNode):
    @property
    def name(self):
        return self._name
    
    @property
    def value(self):
        return self._value

    @property
    def text(self):
        return "{}={}".format(self._name, self._value)

    def __init__(self, parent, name : str, value):
        super().__init__(parent)

        self._name = name
        self._value = value

    
