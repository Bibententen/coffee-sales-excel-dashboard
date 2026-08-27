import matplotlib as mpl
SERIES=["#2a78d6","#eb6834","#1baf7a","#eda100","#e87ba4"]
SEQ=["#cde2fb","#9ec5f4","#6da7ec","#3987e5","#2a78d6","#184f95"]
def use_style():
 mpl.rcParams.update({'figure.facecolor':'#fcfcfb','axes.facecolor':'#fcfcfb','savefig.facecolor':'#fcfcfb','savefig.dpi':150,'savefig.bbox':'tight','figure.figsize':(8,4.5),'axes.edgecolor':'#c3c2b7','axes.grid':True,'axes.axisbelow':True,'axes.spines.top':False,'axes.spines.right':False,'grid.color':'#e1e0d9','font.family':'DejaVu Sans','legend.frameon':False})
