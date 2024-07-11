# Hierarchy Scheme

## main.py
* main
  * Tk (root window)
  * EditedData (editData)
  * BYG2 (app)
    * init
    * setWindows
    * dataNaming
    * createPanels
        * createPanels_FileSelection
          - resize_gBox_FileSelection
          - createPanels_ParameterSelection
          - createPanels_Explain
          - createPanels_Graphics
          - createPanels_Graphics_Toolbar
          - resizePanels
     * fileLoad
     * fileProcess
     * listUpdate
     * chart_ADDandDelete
     * variableNaming
     * updateInfo

## data.py
* EditedData
  * process
    * cal_AeroCoef
      * cal_AeroCoef_CL
      * cal_AeroCoef_CD
      * cal_AeroCoef_Cm
      * cal_AirDensity
    * cal_QuattoEuler
      * cal_QuattoEuler_ROLL
      * cal_QuattoEuler_PITCH
      * cal_QuattoEuler_YAW
    * cal_NED
      * cal_NED_getRefPoints
      * cal_NED_North
      * cal_NED_East
      * cal_NED_Down
    * cal_VeloComp
      * cal_VeloComp_u
      * cal_VeloComp_v
      * cal_VeloComp_w

## graphics.py
* PlotChart
  * init
  * plot
    * create_Charts
    * conf_MouseMovement
    * init_Data
  * on_Click
    * on_Click_create_ChartDetails
    * on_Click_create_FigAxis
    * on_Click_add_CursorText
    * on_Click_get_ClosestData
    * on_Click_update_CursorText
    * on_Click_create_Canvas
  * on_MouseMove
    * on_Move_gen_ExplainText
    * on_Move_get_ClosestData
    * on_Move_update_CursorText
* GraphicManagement
  * init

