import fitz, re
from pathlib import Path
import pandas as pd
d=Path(__file__).resolve().parent.parent/'outputs'/'ACC_v6'
report=fitz.open()
ink='193552';sub='4B6478';turq='006F69'; orange='AD4B23'
def color(h):return tuple(bytes.fromhex(h)[j]/255 for j in range(3))
fonts={'m':'msjh.ttc','b':'msjhbd.ttc','a':'arial.ttf','h':'arialbd.ttf'}
fts={k:fitz.Font(fontfile='C:/Windows/Fonts/'+f) for k,f in fonts.items()}
def tw(t,s,k):return fts[k].text_length(t,fontsize=s)
def tx(x,y,t,s=10,k='m',col=ink,align='l'):
    t=str(t)
    missing=set(a for a in t if not fts[k].has_glyph(ord(a)))
    if missing:print('glyph',missing,t)
    width=tw(t,s,k)
    x-=width*({'r':1,'c':.5,'l':0}[align])
    if x<28 or x+width>568:print('edge',round(x,1),round(x+width,1),t)
    page.insert_text((x,y),t,fontsize=s,fontname='F'+k,color=color(col))
def line(y,col='D4DFE5',wt=.7,x=39,r=556):
    page.draw_line((x,y),(r,y),color=color(col),width=wt)
def start(no,header,title,subtitle):
    global page
    page=report.new_page(width=595,height=842)
    for k,f in fonts.items():page.insert_font(fontname='F'+k,fontfile='C:/Windows/Fonts/'+f)
    tx(39,36,'ME 131     /     VEHICLE DYNAMICS AND CONTROL',9,'h',turq)
    tx(556,36,header,9,'h',sub,'r');line(48,ink,1.25)
    tx(39,84,title,21,'b')
    tx(39,108,subtitle,10.7,'m',sub)
    line(795);tx(39,814,'ACC   /   十車縱向模擬      •      實驗結果與數值核對      /      2026.12.12',8.6,'m',sub)
    tx(556,814,f'{no:02}    /    05',9,'h',turq,'r')
def block(y,lines,s=10.5,lead=17,col=ink):
    for t in lines:tx(39,y,t,s,'m',col);y+=lead
def head(y,t):tx(39,y,t,13,'b',turq)
def graph(y,file,caption):
    h=178.5 if '06_head' in file else 171
    page.insert_image((37,y,558,y+h),filename=str(d/'figures'/(file+'.png')))
    tx(39,y+h+13,caption,9.2,'m',sub)
def table(y,columns,widths,rows,row=21,fs=9.7):
    assert sum(widths)==517
    for i,vals in enumerate([columns]+rows):
        yy=y+i*row
        if i==0 or i%2==0:
            page.draw_rect((39,yy,556,yy+row),color=None,fill=color('E7F1F2' if not i else 'F3F6F8'))
        x=39
        for j,(s,w) in enumerate(zip(vals,widths)):
            k='b' if not i or j==0 else 'm'
            if tw(str(s),fs,k)>w-4: print('wide',s,w,tw(str(s),fs,k))
            tx(x+6 if not j else x+w-6,yy+row*.5+fs*.36,s,fs,k,turq if not i else ink,'l' if not j else 'r')
            x+=w
    line(yy+row)
def note(y,t):
    page.draw_line((39,y-11),(39,y+4),color=color(turq),width=2)
    tx(48,y,t,10.2,'b',ink)
M=pd.read_csv(d/'matlab_results/main.csv')
P=M[M.Hz==0]
errs=pd.read_csv(d/'matlab_results/python_difference.csv').iloc[0]
assert len(M)==36 and len(errs)==11 and errs.max()<1e-7
start(1,'01     /     MAIN RESULTS','執行器響應差異如何影響 ACC 車隊？','十輛車、三種排列、兩種整定。固定控制律，分別檢查末車速度與各車跟馳誤差。')
head(140,'0.25 Hz 的領航車擾動，在異質車隊末端放大了 13.5%')
block(162,['標稱整定下，兩種異質排列的頭尾穩態振幅比均為 1.135。改用覆蓋整定後降至 0.035，代價是','平衡淨車距由 22.5 m 增至 35.0 m。只看平滑減速，兩方案的頭尾 L2 比都小於 1，會漏掉這段放大頻帶。'],10.1)
graph(197,'01_frequency','圖 1　曲線為傳遞函數，圓點為五個頻率的時域擬合。左圖取最慢車輛，右圖為兩種異質排列重合的結果。')
head(418,'平滑減速與恢復的六組結果')
block(439,['領航車在 10 秒開始減速，4 秒內從 25 降至 22 m/s，保持 5 秒後沿對稱曲線恢復。指標涵蓋 0 至 100 秒。'],9.8)
rows=[]
for x in P.itertuples():
    rows.append([x.group+'–'+x.tune,f'{x.tail_peak:.3f}',f'{x.tail_L2:.3f}',f'{x.e_peak:.3f}',f'F{x.e_peak_i}',f'{x.gap_min:.3f}',f'{x.a_peak:.3f}',f'{x.j_peak:.3f}'])
table(455,['組別','頭尾峰值比','頭尾 L2 比','誤差峰值','位置','最小淨距','加速度','Jerk'],[55,77,75,67,48,70,65,60],rows,row=22)
block(629,['誤差與淨距採 m，加速度與 jerk 分別採 m/s² 與 m/s³。峰值取九輛跟隨車在全時窗內的最大絕對值。','位置指誤差峰值所在車輛，F1 最接近領航車。六組最小淨車距均出現在 F1。'],9.45,15,sub)
head(679,'怎麼讀這六組比較')
block(701,['H 為同質組，O 為前快後慢，A 為快慢穿插。N 只依平均時間常數整定，C 涵蓋九個設計點。','固定 N 比較 O 與 A，可見誤差峰值從 F9 移到 F2。固定 O 比較 N 與 C，最大車距誤差下降約 73.5%。','時距和相對速度增益會一起改變。第 4 頁的交叉比較進一步分開兩者的影響。'],10.2)
note(771,'本機 MATLAB R2026b 已實跑通過。36 組主工況的 11 項指定量均與 Python 一致，詳見第 5 頁。')

start(2,'02     /     MODEL & SELECTION','最短可行時距由最慢的設計車輛決定','在本模型與正增益條件下，時距至少須達設計時間常數的兩倍，才可能通過全頻率判據。')
head(142,'模型與穩定性判據')
block(164,['每車只跟隨直接前車。淨距誤差 e = r − d0 − hv，控制命令 u = kp e + kv Δv，執行器滿足 τ da/dt + a = u。'.replace('−','–'),'令 b = kv + kp h，相鄰速度傳遞函數為 G(s) = (kv s + kp) / (τ s³ + s² + b s + kp)。局部穩定條件為 b > τ kp。','令 x = ω²，分母與分子的模平方之差可寫成 x Q(x)。在 x 非負時，Q 的最小值為'],10.0,17)
tx(52,230,'Qmin = kp (kp h² + 2 kv h - 2) - max(0, b - 1/(2τ))²',12.1,'b',turq)
block(253,['Qmin 非負就能排除相鄰速度的頻域放大。它與局部穩定裕度都不隨 τ 增大而增加，故可用最大 τ 檢查區間。','兩方案都落在 Qmin = 0 的邊界。此時 kv 必須精確取 1/(2τ)，故共同網格加入兩個邊界增益。'],9.9)
graph(289,'06_headway','圖 2　固定兩套回授增益後掃描時距。直虛線標出入選時距。增益為包含直流分量的頻率網格最大值。')
head(515,'先篩選時距，再比較相同時距下的代價')
table(532,['方案','設計 τ (s)','通過組數','h (s)','kp (1/s²)','kv (1/s)','代價 J'],[81,95,80,52,70,77,62],
      [['標稱 N','0.35','43,164','0.70','1.50','10/7','0.4484'],['覆蓋 C','0.10–0.60','21,898','1.20','1.50','5/6','0.4397']],22)
block(620,['每方案共 56,610 組。h 為 0.60 至 2.40，kp 為 0.05 至 1.50，kv 為 0.10 至 2.50，三者步距皆為 0.05。','另加入上述兩個 kv 精確值。若只用規則網格，最小可行時距會分別變為 0.75 與 1.25 秒。','各方案在最短時距均有 30 組候選。整定用 2 m/s 的速度變化，每段 5 秒，中間保持 4 秒。分別求得','跨設計工況、車輛與時間的誤差、加速度及 jerk 絕對峰值，以 1 m、1 m/s²、1 m/s³ 歸一後等權平均。','兩者的設計工況不同，J 只用於各自方案內的排序。先比較 J，若差距在 1e-10 內則依序取較小的 kp 與 kv。'],9.95,18)
note(752,'所有車輛由零擾動平衡狀態出發。以各自的 h 初始化，沒有額外延遲、飽和、雜訊或通訊前饋。')


start(3,'03     /     ORDER EFFECTS','末車速度相同，中間車的誤差卻不同','只交換九個時間常數的位置，就能檢驗哪些量會受到排列影響。')
head(139,'順序只改變部分傳遞函數的乘積')
block(160,['H 組全數取 0.35 秒。O 組由 0.10 至 0.60 秒等距排列，間隔 0.0625 秒。A 組按 O 組第 1、9、2、8、3、','7、4、6、5 個時間常數排列。三組平均值相同，只有 O、A 的分布也相同。','領航車至 F9 的速度傳遞函數是九個純量 G 的乘積，交換順序不改變結果。中間車只包含部分乘積，','因此即使末車完全重合，仍可能觀察到不同的局部波動。此推論依賴零初始擾動與單向線性跟馳。'],10,16)
graph(230,'03_speed','圖 3　平滑減速時，F4 的速度曲線隨排列改變。兩種排列的 F9 曲線重合。圖示擷取 8 至 41 秒。')
head(446,'最慢車輛移到隊伍前端時，誤差峰值跟著移動')
block(468,['在本次平滑減速中，O 組的最慢車是 F9，A 組則為 F2。兩種整定下，全隊最大的絕對車距誤差都發生在','這輛車。以覆蓋整定為例，0.060 m 的峰值增至 0.205 m。全隊最小淨距仍由兩組相同的 F1 決定。'],10,16)
graph(508,'02_position','圖 4　每個點是單輛跟隨車在全時窗的誤差峰值。穿插排列使部分慢車較早接收到尚未衰減的擾動。')
block(721,['MATLAB 的 12 對 O、A 測試中，末車速度最大差為 6.66e-15 m/s。標稱整定下的平滑減速在 F4 出現','最大中間速度差 0.293 m/s。覆蓋整定下則是 F2 的 0.116 m/s。'],10.15,17)
note(771,'只憑末車速度無法判斷哪一種排列在各位置都較好。這項結論也不直接適用於含飽和的非線性模型。')

start(4,'04     /     TRADE-OFFS','抑制擾動需要多少額外空間？','同一組前快後慢車隊，先固定時距換增益，再固定增益換時距，分開觀察兩項設計選擇。')
head(140,'以 O 組平滑減速為例')
table(155,['時距與增益','h (s)','kv (1/s)','頭尾 L2 比','誤差峰值 (m)','相鄰頻域峰值'],[120,56,69,85,92,95],
      [['兩者皆為 N','0.70','10/7','0.913','0.226','1.519'],['N 時距、C 增益','0.70','5/6','1.057','0.572','1.783'],
       ['C 時距、N 增益','1.20','10/7','0.736','0.406','1.076'],['兩者皆為 C','1.20','5/6','0.795','0.060','1.000']],21)
block(282,['只增加時距可把本次頭尾 L2 比壓至 0.736，但仍有頻率會在局部放大。改用完整 C 方案可降低誤差，','並消除上述局部放大。四組均固定 kp = 1.50。頻域峰值取九個環節與 4,002 個頻率點的最大值。','以 25 m/s、車長 4.5 m 和靜止淨距 5 m 計，平衡車隊長度由 247.5 增至 360.0 m。每公里車道可容納的','車輛數估計由 37.04 降至 25.32，減少 31.6%。此值由平衡車頭間距換算，實際道路流量尚未量測。'],10,16.5)
head(368,'補充測試將九輛車同時改為未參與整定的時間常數')
graph(382,'04_mismatch','圖 5　測試相鄰設計點的八個中點。每一點皆為同質車隊，使用相同平滑減速軌跡，沒有重新整定。')
block(593,['標稱整定在 τ = 0.50625 與 0.56875 秒時的頭尾 L2 比分別升至 1.070、1.623。覆蓋整定在八點均低於 0.80。','最慢工況下，標稱整定的最低速度降至 19.18 m/s，最大瞬時 jerk 達 12.84 m/s³。模型沒有致動限幅，','故大幅輸出只顯示線性模型的高控制需求，不能直接推論實車也會產生相同加速度。'],9.95,16.5)
head(665,'平均值只與相應的高速參考線比較')
block(687,['採用提案指定的 2 秒有號平均加速度正部及 1 秒有號平均 jerk 負部幅值。36 組主工況速度均高於 20 m/s。','兩個最大值分別為 1.185 m/s²、1.039 m/s³，均低於提案引用的 2.0 與 2.5 參考線。失配補測另有超線，','其中 τ = 0.56875 秒的 N 組有 274 個加速度窗與 174 個 jerk 窗未全程高於 20 m/s，已排除於高速比較。'],9.95,16.5)
note(764,'平均量僅供工程比較。未進行 ISO 15622 全套符合性測試，也未驗證實車安全性或乘坐舒適性。')

start(5,'05     /     NUMERICAL VALIDATION','MATLAB R2026b 實跑與 Python 核對通過','按車隊、整定與頻率配對，36 組工況無重複或遺漏。每組核對 11 項，共 396 個數值。')
head(140,'兩種核對方式均通過 1e-7 的絕對差門檻')
block(162,['本機執行 run_acc.m 產生的 python_difference.csv，比較 MATLAB 記憶體數值與 Python 匯出表。','最大絕對差為最小淨車距的 6.395e-14 m。再將兩份 main.csv 逐列配對，最大差為 9.948e-14 m。','兩者差異來自匯出時保留的十進位數位。以下列出每項在 36 組工況內的最大絕對差。'],10,16.5)
z=pd.read_csv(d/'results/runtime_comparison.csv'); z=z[z.sheet=='main'].set_index('field')
desc=['車頭時距 (s)','車距回授增益 (1/s²)','相對速度增益 (1/s)','最小淨車距 (m)','車距誤差峰值 (m)','頭尾速度峰值比','頭尾速度 L2 比','Jerk 峰值 (m/s³)','加速度峰值 (m/s²)','1 秒負向 jerk 幅值 (m/s³)','2 秒正向加速度 (m/s²)']
fmt=lambda x:'0' if x==0 else f'{x:.3e}'
table(216,['比較量','欄名','MATLAB 程式記錄','兩份 CSV 重算'],[178,91,128,120],
      [[t,f,fmt(errs[f]),fmt(z.loc[f,'max_csv_abs'])] for f,t in zip(errs.index,desc)],17,9.2)
head(447,'週期性的波谷會有多個同樣合理的時間戳')
block(468,['主表另有一項時間戳差異，未納入上述 11 項。H–N 在 0.15 Hz 時的最小淨距皆為 22.387676 m，出現在 F1。','MATLAB 記為 65.4 秒，Python 記為 285.4 秒，相隔整整 33 個週期。兩時刻的淨距差至多 3.56e-15 m。','逐車表的 324 筆中共 5 筆有類似差異，皆相隔整數個週期。時間戳不宜解讀為唯一的最小值發生時刻。'],9.9,16.5)
head(537,'步長、解析解與參數邊界')
block(558,['主模擬使用四階 Runge–Kutta 法。步長由 0.02 降為 0.01 秒後，頭尾 L2 比最大改變 1.60e-7。另以絕對位置','狀態搭配 DOP853 複查六組減速測試，速度最大差 4.15e-8 m/s。兩種語言逐點比對，速度最大差 4.58e-14 m/s。','正弦幅值 0.20 m/s，前 20 秒漸入，最後 80 秒擬合。270 個環節的增益與理論最大差 2.11e-7，相位差低於 0.00004°。','兩方案的 kp 均達搜尋上限。事後只在整定工況擴大 kp 至 10，代價仍下降，故原方案只代表指定網格的選擇。','原時距下，kv 偏離 1% 即失去嚴格不放大性。時距增加 0.05 秒後，所測正負 5% 偏差皆通過。主結果未改選。'],9.6,16.5)
head(661,'依據與可重現性')
block(682,['試設條件沿用 ME 131 期中提案 v6 第 3 至 5 節。時間常數是敏感度分析設定，未對特定量產車進行辨識。','完整設定見 protocol.json。原始 MATLAB 表保存在 matlab_results，跨程式比較見 results/runtime_comparison.csv。'],9.7,16)
for y,t,url in [(725,'Lee & Lee (2025)   /   Sensors 25, 3518   /   Eqs. 21–22     ·     doi.org/10.3390/s25113518','https://doi.org/10.3390/s25113518'),(742,'Ma et al. (2022)   /   Transportation Research Part C 145, 103927     ·     doi.org/10.1016/j.trc.2022.103927','https://doi.org/10.1016/j.trc.2022.103927'),(759,'ISO 15622:2018   /   Adaptive cruise control systems     ·     iso.org/standard/71515.html','https://www.iso.org/standard/71515.html')]:
    tx(39,y,t,9,'a',turq)
    page.insert_link({'kind':fitz.LINK_URI,'from':fitz.Rect(39,y-10,540,y+3),'uri':url})
report.set_metadata({'title':'異質 ACC 車隊的時距整定與 MATLAB 驗證','subject':'ME 131 | ACC v6 numerical results'})
report.subset_fonts()
report.save(d/'ACC_results.pdf',garbage=4,deflate=True)
report.close()
doc=fitz.open(d/'ACC_results.pdf')
for i,p in enumerate(doc):
    p.get_pixmap(matrix=fitz.Matrix(1.22,1.22)).save(Path(__file__).parent/('p%d.png'%(i+1)))
print('pages',len(doc),'size',(d/'ACC_results.pdf').stat().st_size)
