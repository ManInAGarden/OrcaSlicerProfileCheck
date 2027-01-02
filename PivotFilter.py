from InfoTreeClasses import *
from MyGridTable import *

class PivotFilter():
    
    @property
    def machinefilter(self):
        return self._machinefilter

    @machinefilter.setter
    def machinefilter(self, value):
        self._machinefilter = value

    @property
    def processfilter(self):
        return self._process

    @processfilter.setter
    def processfilter(self, value):
        self._processfilter = value

    @property
    def filafilter(self):
        return self._filafilter

    @filafilter.setter
    def filafilter(self, value):
        self._filafilter = value

    def __init__(self):
        self._machinefilter = None
        self._processfilter = None
        self._filafilter = None

    def notfiltered(self, tst : InfoTreeNode):
        t = type(tst)

        if t is InfoTreeFileNode:
            if tst.is_machine_def:
                if self._machinefilter is None:
                    answ = True
                else:
                    answ = tst.pure_filename == self._machinefilter
            elif tst.is_process_def:
                if self._processfilter is None:
                    answ = True
                else:
                    answ = tst.pure_filename == self._processfilter
            elif tst.is_fila_def:
                if self._filafilter is None:
                    answ = True
                else:
                    answ = tst.pure_filename == self._filafilter
            else:
                answ = True
        else:
            answ = True

        return answ
    
    def get_all_valnames(self, topnode : InfoTreeNode):
        keys = self._get_valnames_for(topnode, [])
        keys.sort()
        return keys

    def _get_valnames_for(self, parent : InfoTreeNode, sofar):
        partype = type(parent)
        if partype is InfoTreeValueNode:
            if not parent.name in sofar:
                sofar.append(parent.name)
        else:
            for child in parent.children:
                if self.notfiltered(child):
                    newones = self._get_valnames_for(child, sofar)
                
        return sofar

    def get_all_sourcenames(self, topnode):
        srcnames = self._get_sourcenames_for(topnode, [])
        srcnames.sort()
        return srcnames

    def _get_sourcenames_for(self, parent : InfoTreeNode, sofar):
        partype = type(parent)
        if partype is InfoTreeFileNode:
            fname = parent.filepath
            if fname.endswith(".json") and not fname in sofar:
                sofar.append(fname)
        else:
            for child in parent.children:
                newones = self._get_sourcenames_for(child, sofar)
                
        return sofar

    def set_all_values(self, grid : MyGridTable, topnode : InfoTreeNode):
        self._set_values(grid, topnode)

    def _set_values(self, grid : MyGridTable, parent : InfoTreeNode):
        partype = type(parent)
        if partype is InfoTreeFileNode and parent.filepath.endswith(".json"):
            if self.notfiltered(parent):
                colname = parent.filepath
                for child in parent.children:
                    rowname = child.name
                    value = child.value

                    grid.SetValueByNames(rowname, colname, value)
        else:
            for child in parent.children:
                self._set_values(grid, child)