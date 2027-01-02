
import os
import json
from enum import Enum

class GroupTypeEnum(Enum):
    UNKNOWN = 0
    MACHINE=1
    PROCESS = 2
    FILAMENT= 3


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
    def filepath(self):
        return self._filepath

    @property
    def text(self):
        if self._filepath.endswith("\\"):
            fp = self._filepath[0:-1]
        else:
            fp = self._filepath
        (beg, rest) = os.path.split(fp)
        return rest

    @property
    def group_type(self):
        return self._grouptype

    @property
    def group_type(self):
        return self._group_type
    
    def __init__(self, parent, filepath : str, grouptype : GroupTypeEnum = GroupTypeEnum.UNKNOWN):
        super().__init__(parent)

        self._filepath = filepath.replace("/", os.path.sep)
        if not self._filepath.endswith(os.path.sep):
            self._filepath = self._filepath + os.path.sep

        my_group_type = self._derive_grp_name(self._filepath)
        if my_group_type is GroupTypeEnum.UNKNOWN:
            self._group_type = grouptype
        else:
            self._group_type = my_group_type

        files = os.listdir(self._filepath)
    
        for file in files:
            currf = self._filepath + file

            if os.path.isdir(currf):
                node = InfoTreeDirNode(self, currf, self._group_type)
            else:
                node = InfoTreeFileNode(self, currf, self._group_type)

            self._children.append(node)

    def _derive_grp_name(self, path):
        if path.endswith(os.path.sep):
            p = path[0:-1]
        else:
            p = path
        parts = p.split(os.path.sep)
        lastpart =  parts[-1]
        if lastpart == "filament":
            return GroupTypeEnum.FILAMENT
        elif lastpart == "machine":
            return GroupTypeEnum.MACHINE
        elif lastpart == "process":
            return GroupTypeEnum.PROCESS
        else:
            return GroupTypeEnum.UNKNOWN
        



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

    @property
    def group_type(self):
        return self._group_type

    @property
    def inherits(self):
        return self._inherits

    @property
    def name(self):
        return self._name

    @property
    def dispname(self):
        parts = self._filepath.split(os.path.sep)
        return parts[-1]

    @property
    def is_machine_def(self):
        return self._ismachine

    @property
    def is_process_def(self):
        return self._isprocess

    @property
    def is_fila_def(self):
        return self._isfila

    @property
    def pure_filename(self):
       return os.path.basename(self._filepath)

    
    def __init__(self, parent, filepath: str, grouptype : GroupTypeEnum = GroupTypeEnum.UNKNOWN):
        super().__init__(parent)
        self._haserror = False
        self._filepath = filepath
        self._group_type = grouptype
        self._name = ""
        self._inherits = ""
        self._ismachine = os.path.sep + "machine" + os.path.sep in self._filepath
        self._isprocess = os.path.sep + "process" + os.path.sep in self._filepath
        self._isfila = os.path.sep + "filament" + os.path.sep in self._filepath

        if self.filepath.endswith(".json"):
            try:
                with open(self._filepath, "r") as f:
                    data = json.load(f)

                for k, v in data.items():
                    node = InfoTreeValueNode(self, k, v)
                    self._children.append(node)

            except json.JSONDecodeError:
                self._haserror = True

        #collect important values from the file's content
        for child in self._children:
            if child.name == "inherits":
                self._inherits = child.value
            elif child.name == "name":
                self._name = child.value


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

    @property
    def group_type(self):
        return self._parent.group_type


    def __init__(self, parent, name : str, value):
        super().__init__(parent)

        self._name = name
        self._value = value

    
