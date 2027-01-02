import wx
import wx.grid

class MyGridTable(wx.grid.GridTableBase):

    def __init__(self, rowlabels, collabels):
        super().__init__()
        self._data = {}
        self._rowlabels = rowlabels
        self._collabels = collabels
    
    def GetNumberRows(self):
        return len(self._rowlabels)

    def GetNumberCols(self):
        return len(self._collabels)

    def GetColLabelValue(self, col):
        assert self._collabels is not None
        return self._collabels[col]

    def GetRowLabelValue(self, row):
        assert self._rowlabels is not None
        return self._rowlabels[row]

    def IsEmptyCell(self, row, col):
        if not (row, col) in self._data:
            return True

        return False

    def GetValue(self, row : int, col : int):
        if not (row, col) in self._data: return None

        return self._data[(row, col)]

    def SetValueByNames(self, rowname : str, colname : str, value):
        try:
            col = self._collabels.index(colname)
        except:
            #raise Exception("Column name {} does not exist".format(colname))
            print("Column name {} does not exist".format(colname))

        try:
            row = self._rowlabels.index(rowname)
        except:
            #raise Exception("Row name {} does not exist".format(rowname))
            print("Row name {} does not exist".format(rowname))

        self.SetValue(row, col, value)
        
    def SetValue(self, row, col, value):
        self._data[(row, col)] = str(value)


                
