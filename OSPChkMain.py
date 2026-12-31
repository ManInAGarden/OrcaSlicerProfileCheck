import os
import sys
import shutil
import tempfile as tmpf
import platform

import wx
import wx.adv

from ConfigReader import *

import GeneratedGUI as gg
from SmallGuiHelper import GuiHelper
import mylogger as mylo
from InfoTreeClasses import *
from MyGridTable import *

class OSPCMain(gg.mOSPCMain):

    def __init__(self, parent ):
        super().__init__(parent)
        self._version = "1.0.0"
        GuiHelper.set_icon(self)
        self.init_environ()
        self.init_prog()
        self.init_logging()
        self.init_gui()

    @property
    def configuration(self):
        return self._configuration

    def expand_dvalue(self, d : dict, name : str) -> dict:
        """expand any value in the dict with the given key recursively
        and return a coopy of the dict"""
        answ = {}
        for key, val in d.items():
            valt = type(val)
            if valt is str:
                if type(key) is str and key==name:
                    newval = os.path.expandvars(val)
                    answ[key] = newval
                else:
                    answ[key] = val
            elif valt is dict:
                answ[key] = self.expand_dvalue(val, name)
            else:
                answ[key] = val

        return answ

    def expand_dvalueO(self, d : dict, name : str):
        """expand any value in the dict with the given key recursively"""
        for key, val in d.items():
            valt = type(val)
            if valt is str:
                if type(key) is str and key==name:
                    newval = os.path.expandvars(val)
                    d[key] = newval #oh oh does this work?!?
            elif valt is dict:
                self.expand_dvalue(val, name)

    def makesuredirexists(cls, filename):
        """make sure the path for a given filename exists, so that the file maybe created in that place"""
        dname = os.path.dirname(filename)
        if os.path.exists(dname):
            if os.path.isdir(dname):
                return
            else:
                raise Exception("Path {} existst but is no directory".format(dname))

        os.makedirs(dname, exist_ok=True)

    def init_environ(self):
        self._user = os.environ["USERNAME"]
        appdtap = os.environ["AppData"]
        self._appdatapath = os.path.join(appdtap, "OSPC")
        self.makesuredirexists(os.path.join(self._appdatapath, "dummifile"))


    def init_orca_pathes(self):
        cdict = self._configuration.get_section("orcapathes")
        xcdict = self.expand_dvalue(cdict, "orcasys")
        xcdict2 = self.expand_dvalue(cdict, "orcauser")

        self._orcasysprofiles = xcdict.get("orcasys")
        self._orcauserprofiles = xcdict2.get("orcauser")
        
    def init_logging(self):
        cdict = self._configuration.get_section("logging")
        confdict = self.expand_dvalue(cdict, "user")
        
        lvl = confdict.get("level")
        fname = confdict.get("filename")
        rotsize = confdict.get("maxbytes")

        self.logger = mylo.Logger(lvl)
        self.logger.add_handler(mylo.RotatingFileHandler(fname, rotsize))
        self.logger.info("INF Started IceDB V{} log level is {}", self._version, lvl)

    @property
    def applicationpath(self):
        """return the path wehere the appplication is located
        these files may only be modified by an admin"""
        return self._apppath
    
    @property
    def appdatapath(self):
        """property to get the path where all user modifiable data are located"""
        return self._appdatapath

    @property
    def docarchive(self):
        return self._docarchive


    def _get_app_path(self):
        if getattr(sys, 'frozen', False):
            return os.path.dirname(sys.executable)
        elif __file__:
            return os.path.dirname(__file__)
        else:
            raise Exception("Unsupported constellation when trying to get application path")


    def _get_last_dir(self, p : str):
        """getting the last dir element of a path"""
        parts = os.path.split(p)
        l = len(parts)
        return parts[l-1]
    
    def _get_all_but_last_dir(self, p : str):
        """getting all but the last dir"""
        parts = os.path.split(p)
        return parts[0]


    def _ensure_config(self, cnfname):
        """make sure the config exists. if not try to create it from a distributed version
		"""
        tgtcnfpath = os.path.join(self.appdatapath, cnfname)
        if os.path.exists(tgtcnfpath) and os.path.isfile(tgtcnfpath):
            return

        done = False
        #try an already existing conf file in the application path and copy it to the appdata path
        distcnfpath = os.path.join(self.applicationpath, cnfname)
        done = self.trycopycnf(distcnfpath, tgtcnfpath)

        if done:
            return
        
		#try windows default from the application path
        distcnfpath = os.path.join(self._apppath, "AncPicDb######.conf")
        osname = platform.system()
        done = self.trycopycnf(distcnfpath.replace("######", osname), tgtcnfpath)

        if not done:
            raise Exception("No configuration was found and also could not be created from the os-specific configs")

        return    
    
    def trycopycnf(self, src, tgt):
        if os.path.exists(src) and os.path.isfile(src):
            shutil.copy(src, tgt)
            return True
        else:
            return False


    def init_prog(self):
            self._apppath = self._get_app_path()
            cnfname = "OSPC.conf"
    
            self._ensure_config(cnfname)
            self._configuration = ConfigReader(os.path.join(self.appdatapath, cnfname))
    
            self.init_orca_pathes()

    
    def init_gui(self):
            """fill the gui for the first time. This includes to fetch all initially needed data from the DB"""
            
            #heavily used data with only a small number of records
            self.logger.debug("Initialising the GUI starting")
            
            #self.m_mainWindowSB.SetStatusText("DB: {0}".format(self.dbname), 0)
            
            self._csvexpsettings = None

            self.refresh_dash()
            self.logger.debug("Initialising the GUI done")

    def refresh_dash(self):
        """do a complete refresh of the main GUI with the list of recipes"""
        
        self.logger.debug("Refreshing the dash")
        self._systop = InfoTreeDirNode(None, self._orcasysprofiles)
        self._usertop = InfoTreeDirNode(None, self._orcauserprofiles)
        self._machines = self._get_groupnames(self._systop, GroupTypeEnum.MACHINE)
        self._machines = self._get_groupnames(self._usertop, GroupTypeEnum.MACHINE, self._machines)
        self._processes = self._get_groupnames(self._systop, GroupTypeEnum.PROCESS, [])
        self._processes = self._get_groupnames(self._usertop, GroupTypeEnum.PROCESS, self._processes)
        self._filas = self._get_groupnames(self._systop, GroupTypeEnum.FILAMENT, [])
        self._filas = self._get_groupnames(self._usertop, GroupTypeEnum.FILAMENT, self._filas)
        GuiHelper.set_combo_choices(self.m_machineCB, self._machines)
        GuiHelper.set_combo_choices(self.m_processCB, self._processes)
        GuiHelper.set_combo_choices(self.m_filamentCB, self._filas)
        selp = self.m_mainNB.GetSelection()
        if selp == 0:
            self._show_orca_infos(self._systop, self.m_systemTreeCtrl)
            self._show_orca_infos(self._usertop, self.m_userTreeCtrl)
        elif selp == 1:
            self._refresh_pivot(self._systop, self._usertop)

    def _get_groupnames(self, top : InfoTreeDirNode, grptype : GroupTypeEnum, sofar : list = []):
        answ = sofar

        t = type(top)
        if t is InfoTreeValueNode:
            return answ
        
        if top.group_type == grptype and t is InfoTreeFileNode:
            if top.filepath.endswith(".json") and not top.filepath in answ:
                answ.append(top.dispname)

        for child in top._children:
            answ = self._get_groupnames(child, grptype, answ)

        return answ

    def _refresh_pivot(self, systop, usertop):
        currmach = GuiHelper.get_val(self.m_machineCB, self._machines)
        valnames = self._get_all_valnames(systop)
        valnames += self._get_all_valnames(usertop)
        srcnames = self._get_all_sourcenames(systop)
        srcnames += self._get_all_sourcenames(usertop)

        self._grid = MyGridTable(valnames, srcnames)

        self._set_all_values(self._grid, systop)
        self._set_all_values(self._grid, usertop)
        self.m_pivotGrid.SetTable(self._grid)

    def _set_all_values(self, grid : MyGridTable, topnode : InfoTreeNode):
        self._set_values(grid, topnode)

    def _set_values(self, grid : MyGridTable, parent : InfoTreeNode):
        partype = type(parent)
        if partype is InfoTreeFileNode and parent.filepath.endswith(".json"):
            colname = parent.filepath
            for child in parent.children:
                rowname = child.name
                value = child.value

                grid.SetValueByNames(rowname, colname, value)
        else:
            for child in parent.children:
                self._set_values(grid, child)

    def _get_all_valnames(self, topnode : InfoTreeNode):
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
                newones = self._get_valnames_for(child, sofar)
                
        return sofar

    def _get_all_sourcenames(self, topnode):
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


    def _add_child(self, tctrl : wx.TreeCtrl, parent, child : InfoTreeNode):
        lastnode = tctrl.AppendItem(parent, child.text)
        for grandchild in child.children:
            self._add_child(tctrl, lastnode, grandchild)

    def _show_orca_infos(self, topdir : InfoTreeDirNode, tctrl : wx.TreeCtrl):
        toppar = tctrl.AddRoot(topdir.text)
        for c in topdir.children:
            self._add_child(tctrl, toppar, c)

    # Handlers for OSPChkMain events.

    def quit( self, event ):
        """The user selected the menu item "close AncPicDb" """
        self.logger.info("Quitting OSPC")
        self.Close()

    def onRefreshClicked(self, event):
        self.refresh_dash()

    
if __name__ == '__main__':
    app = wx.App()
    frm = OSPCMain(None)
    frm.Show()
    app.MainLoop()