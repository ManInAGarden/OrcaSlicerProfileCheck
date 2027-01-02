# -*- coding: utf-8 -*-

###########################################################################
## Python code generated with wxFormBuilder (version 4.2.1-0-g80c4cb6)
## http://www.wxformbuilder.org/
##
## PLEASE DO *NOT* EDIT THIS FILE!
###########################################################################

import wx
import wx.xrc
import wx.grid

import gettext
_ = gettext.gettext

###########################################################################
## Class mOSPCMain
###########################################################################

class mOSPCMain ( wx.Frame ):

    def __init__( self, parent ):
        wx.Frame.__init__ ( self, parent, id = wx.ID_ANY, title = _(u"Orca Slicer Profile Check"), pos = wx.DefaultPosition, size = wx.Size( 1073,755 ), style = wx.DEFAULT_FRAME_STYLE|wx.TAB_TRAVERSAL )

        self.SetSizeHints( wx.DefaultSize, wx.DefaultSize )

        gbSizer1 = wx.GridBagSizer( 0, 0 )
        gbSizer1.SetFlexibleDirection( wx.BOTH )
        gbSizer1.SetNonFlexibleGrowMode( wx.FLEX_GROWMODE_SPECIFIED )

        self.m_mainNB = wx.Notebook( self, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_structureViewNBP = wx.Panel( self.m_mainNB, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.TAB_TRAVERSAL )
        gbSizer2 = wx.GridBagSizer( 0, 0 )
        gbSizer2.SetFlexibleDirection( wx.BOTH )
        gbSizer2.SetNonFlexibleGrowMode( wx.FLEX_GROWMODE_SPECIFIED )

        self.m_staticText1 = wx.StaticText( self.m_structureViewNBP, wx.ID_ANY, _(u"System"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText1.Wrap( -1 )

        gbSizer2.Add( self.m_staticText1, wx.GBPosition( 0, 0 ), wx.GBSpan( 1, 1 ), wx.ALL, 5 )

        self.m_userDirL = wx.StaticText( self.m_structureViewNBP, wx.ID_ANY, _(u"User"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_userDirL.Wrap( -1 )

        gbSizer2.Add( self.m_userDirL, wx.GBPosition( 0, 1 ), wx.GBSpan( 1, 1 ), wx.ALL, 5 )

        self.m_systemTreeCtrl = wx.TreeCtrl( self.m_structureViewNBP, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.TR_DEFAULT_STYLE )
        gbSizer2.Add( self.m_systemTreeCtrl, wx.GBPosition( 1, 0 ), wx.GBSpan( 1, 1 ), wx.ALL|wx.EXPAND, 5 )

        self.m_userTreeCtrl = wx.TreeCtrl( self.m_structureViewNBP, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.TR_DEFAULT_STYLE )
        gbSizer2.Add( self.m_userTreeCtrl, wx.GBPosition( 1, 1 ), wx.GBSpan( 1, 1 ), wx.ALL|wx.EXPAND, 5 )


        gbSizer2.AddGrowableCol( 0 )
        gbSizer2.AddGrowableCol( 1 )
        gbSizer2.AddGrowableRow( 1 )

        self.m_structureViewNBP.SetSizer( gbSizer2 )
        self.m_structureViewNBP.Layout()
        gbSizer2.Fit( self.m_structureViewNBP )
        self.m_mainNB.AddPage( self.m_structureViewNBP, _(u"Strukturansicht"), False )
        self.m_pivotViewNBP = wx.Panel( self.m_mainNB, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.HSCROLL|wx.TAB_TRAVERSAL|wx.VSCROLL )
        gbSizer4 = wx.GridBagSizer( 0, 0 )
        gbSizer4.SetFlexibleDirection( wx.BOTH )
        gbSizer4.SetNonFlexibleGrowMode( wx.FLEX_GROWMODE_SPECIFIED )

        self.m_button1 = wx.Button( self.m_pivotViewNBP, wx.ID_ANY, _(u"Refresh"), wx.DefaultPosition, wx.DefaultSize, 0 )
        gbSizer4.Add( self.m_button1, wx.GBPosition( 0, 0 ), wx.GBSpan( 1, 1 ), wx.ALL, 5 )

        self.m_staticText3 = wx.StaticText( self.m_pivotViewNBP, wx.ID_ANY, _(u"Maschine:"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText3.Wrap( -1 )

        gbSizer4.Add( self.m_staticText3, wx.GBPosition( 0, 1 ), wx.GBSpan( 1, 1 ), wx.ALIGN_CENTER_VERTICAL|wx.ALIGN_RIGHT|wx.ALL, 5 )

        m_machineCBChoices = []
        self.m_machineCB = wx.ComboBox( self.m_pivotViewNBP, wx.ID_ANY, _(u"Combo!"), wx.DefaultPosition, wx.DefaultSize, m_machineCBChoices, wx.CB_READONLY )
        gbSizer4.Add( self.m_machineCB, wx.GBPosition( 0, 2 ), wx.GBSpan( 1, 1 ), wx.ALL|wx.EXPAND, 5 )

        self.m_staticText4 = wx.StaticText( self.m_pivotViewNBP, wx.ID_ANY, _(u"Prozess:"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText4.Wrap( -1 )

        gbSizer4.Add( self.m_staticText4, wx.GBPosition( 0, 3 ), wx.GBSpan( 1, 1 ), wx.ALIGN_CENTER_VERTICAL|wx.ALIGN_RIGHT|wx.ALL, 5 )

        m_processCBChoices = []
        self.m_processCB = wx.ComboBox( self.m_pivotViewNBP, wx.ID_ANY, _(u"Combo!"), wx.DefaultPosition, wx.DefaultSize, m_processCBChoices, wx.CB_READONLY )
        gbSizer4.Add( self.m_processCB, wx.GBPosition( 0, 4 ), wx.GBSpan( 1, 1 ), wx.ALL|wx.EXPAND, 5 )

        self.m_staticText5 = wx.StaticText( self.m_pivotViewNBP, wx.ID_ANY, _(u"Filament:"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText5.Wrap( -1 )

        gbSizer4.Add( self.m_staticText5, wx.GBPosition( 0, 5 ), wx.GBSpan( 1, 1 ), wx.ALIGN_CENTER_VERTICAL|wx.ALIGN_RIGHT|wx.ALL, 5 )

        m_filamentCBChoices = []
        self.m_filamentCB = wx.ComboBox( self.m_pivotViewNBP, wx.ID_ANY, _(u"Combo!"), wx.DefaultPosition, wx.DefaultSize, m_filamentCBChoices, wx.CB_READONLY )
        gbSizer4.Add( self.m_filamentCB, wx.GBPosition( 0, 6 ), wx.GBSpan( 1, 1 ), wx.ALL|wx.EXPAND, 5 )

        self.m_pivotGrid = wx.grid.Grid( self.m_pivotViewNBP, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, 0 )

        # Grid
        self.m_pivotGrid.CreateGrid( 5, 5 )
        self.m_pivotGrid.EnableEditing( False )
        self.m_pivotGrid.EnableGridLines( True )
        self.m_pivotGrid.EnableDragGridSize( True )
        self.m_pivotGrid.SetMargins( 0, 0 )

        # Columns
        self.m_pivotGrid.EnableDragColMove( False )
        self.m_pivotGrid.EnableDragColSize( True )
        self.m_pivotGrid.SetColLabelAlignment( wx.ALIGN_CENTER, wx.ALIGN_CENTER )

        # Rows
        self.m_pivotGrid.EnableDragRowSize( True )
        self.m_pivotGrid.SetRowLabelSize( 230 )
        self.m_pivotGrid.SetRowLabelAlignment( wx.ALIGN_LEFT, wx.ALIGN_CENTER )

        # Label Appearance

        # Cell Defaults
        self.m_pivotGrid.SetDefaultCellAlignment( wx.ALIGN_LEFT, wx.ALIGN_TOP )
        gbSizer4.Add( self.m_pivotGrid, wx.GBPosition( 1, 0 ), wx.GBSpan( 1, 7 ), wx.ALL|wx.EXPAND, 5 )


        gbSizer4.AddGrowableCol( 2 )
        gbSizer4.AddGrowableCol( 4 )
        gbSizer4.AddGrowableCol( 6 )
        gbSizer4.AddGrowableRow( 1 )

        self.m_pivotViewNBP.SetSizer( gbSizer4 )
        self.m_pivotViewNBP.Layout()
        gbSizer4.Fit( self.m_pivotViewNBP )
        self.m_mainNB.AddPage( self.m_pivotViewNBP, _(u"Pivotansicht"), False )

        gbSizer1.Add( self.m_mainNB, wx.GBPosition( 0, 0 ), wx.GBSpan( 1, 1 ), wx.ALL|wx.EXPAND, 5 )


        gbSizer1.AddGrowableCol( 0 )
        gbSizer1.AddGrowableRow( 0 )

        self.SetSizer( gbSizer1 )
        self.Layout()
        self.m_statusBar1 = self.CreateStatusBar( 1, wx.STB_SIZEGRIP, wx.ID_ANY )
        self.m_menubar1 = wx.MenuBar( 0 )
        self.m_fileMenu = wx.Menu()
        self.m_exitMenuItem = wx.MenuItem( self.m_fileMenu, wx.ID_ANY, _(u"Beenden")+ u"\t" + u"Ctrl+Q", wx.EmptyString, wx.ITEM_NORMAL )
        self.m_fileMenu.Append( self.m_exitMenuItem )

        self.m_menubar1.Append( self.m_fileMenu, _(u"Datei") )

        self.m_helpMenu = wx.Menu()
        self.m_aboutMenu = wx.MenuItem( self.m_helpMenu, wx.ID_ANY, _(u"Über OSPC"), wx.EmptyString, wx.ITEM_NORMAL )
        self.m_helpMenu.Append( self.m_aboutMenu )

        self.m_menubar1.Append( self.m_helpMenu, _(u"Hilfe") )

        self.SetMenuBar( self.m_menubar1 )


        self.Centre( wx.BOTH )

        # Connect Events
        self.m_button1.Bind( wx.EVT_BUTTON, self.onRefreshClicked )
        self.m_machineCB.Bind( wx.EVT_COMBOBOX, self.onMachineSelected )
        self.m_processCB.Bind( wx.EVT_COMBOBOX, self.onProcessSelected )
        self.m_filamentCB.Bind( wx.EVT_COMBOBOX, self.onFilamentSelected )
        self.Bind( wx.EVT_MENU, self.quit, id = self.m_exitMenuItem.GetId() )

    def __del__( self ):
        pass


    # Virtual event handlers, override them in your derived class
    def onRefreshClicked( self, event ):
        event.Skip()

    def onMachineSelected( self, event ):
        event.Skip()

    def onProcessSelected( self, event ):
        event.Skip()

    def onFilamentSelected( self, event ):
        event.Skip()

    def quit( self, event ):
        event.Skip()


