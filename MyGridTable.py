import wx
import wx.grid

class MyGridTable(wx.grid.GridTableBase):
    def __init__(self, rowlables, collables):
        super().__init__()
        self._datarows = []
        self._rowlabels = rowlables
        self._collabels = collables

        for i in range(0, len(rowlables)):
            self._datarows.append(None)

    def GetNumberRows(self):
        return len(self._rowlabels)

    def GetNumberCols(self):
        return len(self._collabels)

    def GetColLabelValue(self, col):
        if self._collabels:
            return self._collabels[col]

    def GetRowLabelValue(self, row):
        if self._rowlabels:
            return self._rowlabels[row]

    def IsEmptyCell(self, row, col):
        dr = self._get_data_row(row)
        if dr is None: return True
        dta = dr.get_child(col)
        if dta is None: return True

        return False

    def GetValue(self, row, col):
        dr = self._get_data_row(row)
        if dr is None: return None

        dta = dr.get_child(col)
        if dta is None: return None

        return dta.value

    def SetValue(self, rowname, colname, value):
        try:
            col = self._collabels.index(colname)
        except:
            raise Exception("Column name {} does not exist".format(colname))

        try:
            row = self._rowlabels.index(rowname)
        except:
            raise Exception("Row name {} does not exist".format(rowname))

        datarow = self._get_data_row(row)
        if datarow is None:
            datarow = MyDataRow(row)

        elem = MyDataElement(row, col, value)
        datarow.add_child(elem, col)


    def _get_data_row(self, rownum):
        return self._datarows[rownum]


class MyDataElement():
    @property
    def row(self):
        return self._row

    @property
    def col(self):
        return self._col

    @property
    def value(self):
        return self._value

    @col.setter
    def col(self, value):
        self._col = value
     
    def __init__(self, row, col, value):
        self._row = row
        self._col = col
        self._value = value

class MyDataRow():
    @property
    def rownum(self):
        return self._rownum
    
    def __init__(self, rownum):
        self._rownum = rownum
        self._children = []

    def get_child(self, colnum):
        for child in self._children:
            if child.colnum == colnum:
                return child

        return None

    def add_child(self, elem, col):
        """replaces the child if it already exists or adds a new child"""
        i = 0
        pos = -1
        for child in self._children:
            if child.col == col:
                pos = i
                break
            i += 1

        elem.col = col

        if pos > -1:
            self._children[pos] = elem
        else:
            self._children.append(elem)
                
