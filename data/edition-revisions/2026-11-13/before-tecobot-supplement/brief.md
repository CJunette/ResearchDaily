# 学术早报 · 2026-11-13

今日共 9 篇，预计 52 分钟。所有入选文章均已阅读全文；系统不会用摘要级总结补位。

## 如果今天只能读两篇

- [TACTIC: Tactile and Vision Conditioned Contact-Centric Control for Whole-Arm Manipulation](https://roboticsproceedings.org/rss22/p060.html)：让机械臂用整条胳膊托、推和翻动物体，同时根据触碰位置调整动作；在假人任务中比模仿学习更常成功，但还没有真人安全证据。
- [Attribution Gradients: Incrementally Unfolding Citations for Critical Examination of Attributed AI Answers](https://doi.org/10.1145/3830398.3830624)：把 AI 答案里的引文逐层展开成支持、反对和原始出处，15 人实验中，读者随后改写论断更准确，但查证仍然费脑。

## 核心兴趣

### 1. Attribution Gradients: Incrementally Unfolding Citations for Critical Examination of Attributed AI Answers

- **作者：** Hita Kambhamettu、Alyssa Hwang、Philippe Laban、Andrew Head
- **平台与年份：** Proceedings of the 39th Annual ACM Symposium on User Interface Software and Technology，2026
- **类型：** proceedings-article；正式发表或会议收录；早报已核对全文
- **链接：** [论文页面](https://doi.org/10.1145/3830398.3830624) · [本次阅读全文入口](https://arxiv.org/html/2510.00361v2)
- **影响力指标：** OpenAlex（可能合并预印本） 引用数 4（查询于 2026-11-13）
- **阅读时间：** 约 6 分钟

**说人话：** 把 AI 答案里的引文逐层展开成支持、反对和原始出处，15 人实验中，读者随后改写论断更准确，但查证仍然费脑。

**它在解决什么：** 一个引用编号没有告诉读者，原文究竟支持了哪句话，还是只转引别人的结果。

**怎么做的：** 在 OpenSciLM 上加入论断拆分、证据分组、原文定位和二级引文展开；15 名学生交叉使用它与可向论文提问的 ChatDOC，每题阅读10分钟，再闭卷改写。

**主要贡献：**
  - 把论断到原始证据串成可逐步展开的交互路径
  - 用闭卷改写检验读者实际理解，而非只问是否信任系统

**相较以往工作的 delta：** 已有阅读工具提供预览、问答或原文跳转；本文把这些步骤串起来，并能继续追溯被引文献。整体改写评分4.00对2.87；没有逐项拆出各功能的独立贡献。

**证据够不够：** 盲评改写的正确性、忠实度等优于基线，心理负担无显著差异。记忆题偏向本系统抽取的证据，51.3%对17.3%应谨慎解释。

**局限：** 仅15名学生、两道短任务；改写主要由一位外部评审评分。附录113条证据核验显示证据级别分类并不可靠，二级支持仅46.8%确为转引，不能把颜色当事实裁决。

**为什么值得你读：** 适合思考科研阅读助手怎样帮助人核查论断，而不是只生成更顺滑的摘要。

**优先看：** 图1、3—5；第3—5节与附录A.1。

### 2. X-Hinges: 3D Printing Self-Sensing Compliant Mechanisms for Continuous and Multi-DOF Motion Sensing

- **作者：** Xiang Chang、Haiyang Yan、Stefanie Mueller、Jiaji Li
- **平台与年份：** Proceedings of the 39th Annual ACM Symposium on User Interface Software and Technology，2026
- **类型：** proceedings-article；正式发表或会议收录；早报已核对全文
- **链接：** [论文页面](https://doi.org/10.1145/3830398.3830598) · [本次阅读全文入口](https://arxiv.org/html/2609.11077v1)
- **影响力指标：** OpenAlex 引用数 0（查询于 2026-11-13）
- **阅读时间：** 约 6 分钟

**说人话：** 用三种打印材料把关节和传感线路一起做出来，让柔性关节知道自己往哪边弯；但三方向同时测量的角度误差仍约7度。

**它在解决什么：** 打印物体会动以后，另贴传感器很麻烦；只用一种导电材料，又难分清电阻变化来自哪个方向。

**怎么做的：** 高电阻材料负责感知形变、低电阻材料负责走线、绝缘TPU做主体；成对线路抵消部分串扰，再用时间卷积模型把电阻历史译成角度和位移。

**主要贡献：**
  - 在一次多材料打印中集成连续多方向形变感知
  - 提供读出电路、设计工具和基于相机标记的逐件校准流程

**相较以往工作的 delta：** 已有MetaSense、LattiSense等已把感知放进打印结构，但多轴连续解码受限；本文分开感知材料与走线，并为各方向配置线路。代价是专用电路、逐件校准与材料迟滞。

**证据够不够：** 三自由度原型横向、纵向角度MAE7.35°、6.59°，位移1.35毫米；131093样本来自一条约44分钟记录，按时间切分。跨打印单轴误差10.02°经校准降至3.96°。

**局限：** 三轴性能只在一个原型验证，不能把时间点数量当独立样件数量。单轴42万次耐久测试也不能证明三轴解码精度长期不变；手套、灯和游戏是演示，非长期用户验证。

**为什么值得你读：** 把器件设计、制造和算法的贡献分开看，能判断新感知方案究竟省了哪一步，以及为校准付出什么。

**优先看：** 图2、15—16；第3、5、8—9节及附录A.3、A.6。

### 3. Collascope: Supporting Serendipitous Asset Exploration for Collage-Based Storytelling

- **作者：** Jiayi Zhou、Longji Huang、Lvmin Zhang、Yun Wang、Zeyu Wang、Maneesh Agrawala、Huamin Qu、Anyi Rao
- **平台与年份：** Proceedings of the 39th Annual ACM Symposium on User Interface Software and Technology，2026
- **类型：** proceedings-article；正式发表或会议收录；早报已核对全文
- **链接：** [论文页面](https://doi.org/10.1145/3830398.3830573) · [本次阅读全文入口](https://arxiv.org/html/2608.01267v1)
- **影响力指标：** OpenAlex 引用数 0（查询于 2026-11-13）
- **阅读时间：** 约 5 分钟

**说人话：** 做拼贴时，不必先想好要搜什么：这个工具让人沿着故事、颜色或形状找素材，意外找到的东西还能反过来改变故事。

**它在解决什么：** 普通关键词搜索适合找已知目标，但创作意图常在挑选和拼接素材时才逐渐形成。

**怎么做的：** 把故事拆成可修改的场景组，用文字联想扩展概念，再将图像表示投影到颜色、形状、风格和情绪方向检索已有素材；12人交叉对比普通搜索，并完成开放创作。

**主要贡献：**
  - 把故事意图、素材关系与拼贴画布放在同一可回溯流程中
  - 用按属性检索支持难以用关键词描述的素材联想

**相较以往工作的 delta：** MetaMap等已有概念或相似图片探索；本文将属性投影检索用于已有素材库，并与持续变化的故事及画布关联。10分制探索评分8.50对6.29，但目标明确时部分用户仍偏好直接搜索。

**证据够不够：** 两项10分钟交叉任务中，探索与表达评分较高；其余创造力指标和工作负担差异未显著。访谈及作品显示用户会替换角色、调整故事，支持探索过程变化，尚不证明作品客观更好。

**局限：** 仅12人、2403份精选素材；多项统计比较未校正。基线同时移除多个功能，无法分离属性检索的独立贡献；附录D主要给检索案例，没有大规模检索准确率验证。

**为什么值得你读：** 适合把研究问题从“AI能生成什么”转向“人怎样借现有材料逐步形成想法”。

**优先看：** 图3—6、8—9；第4—7节及附录B—D。

## 邻近领域

### 4. TACTIC: Tactile and Vision Conditioned Contact-Centric Control for Whole-Arm Manipulation

- **作者：** Rishabh Madan、Angchen Xie、Samantha Saak、Andres Blanco、Dohyeok Lee、Sarah Grace Brown、Yunting Yan、Mark Zolotas、Jose Barreiros、Tapomayukh Bhattacharjee
- **平台与年份：** Robotics: Science and Systems (RSS) 2026，2026
- **类型：** proceedings-article；正式发表或会议收录；早报已核对全文
- **链接：** [论文页面](https://roboticsproceedings.org/rss22/p060.html) · [本次阅读全文入口](https://arxiv.org/html/2607.09218v2)
- **影响力指标：** OpenAlex 引用数 1（查询于 2026-11-13）
- **阅读时间：** 约 7 分钟

**说人话：** 让机械臂用整条胳膊托、推和翻动物体，同时根据触碰位置调整动作；在假人任务中比模仿学习更常成功，但还没有真人安全证据。

**它在解决什么：** 接触会沿机械臂移动，只看夹爪或画面，难以知道哪里压得过重；纯学习模型又可能预测出不合理的接触。

**怎么做的：** 结合RGB-D、22个压力传感器和关节状态，反复预测短期动作；已知运动学负责物理几何，学习模型预测接触变化，并优先尝试能减轻接触力的动作。

**主要贡献：**
  - 把接触位置直接用于动作采样及混合预测，而非仅作为输入特征
  - 同时测试感知、采样和混合模型，并开放触觉皮肤及采集装置

**相较以往工作的 delta：** 已有整臂触觉控制与世界模型；本文将接触表示、按接触方向采样及运动学约束组合。模拟迷宫成功率87.2%，移除触觉和接近图降至63.5%；真实翻身12/20对模仿学习3/20。

**证据够不够：** 模拟消融支持三个设计的作用；真实搬腿14/20对5/20，仍低于专家20/20。力超限次数较少不等于无危险，也受任务时长影响；真人舒适度没有测试。

**局限：** 真实迷宫每方法仅5次，护理用约46磅假人；稀疏传感器仅测法向力，漏测区域及摩擦仍可能出问题。没有形式化安全保证，需要底层柔顺控制及急停。

**为什么值得你读：** 2026-07-13正式发表于RSS2026；本次按180天回退，非新近论文。展示怎样把已有物理知识与学习模型分工，也提醒评估成功率、超力次数和真人安全应分别讨论。

**优先看：** 图2；表II—VI；第IV、VI、VII节，附录C、E、G、H。

### 5. DirectFisheye-GS: Enabling Native Fisheye Input in Gaussian Splatting with Cross-View Joint Optimization

- **作者：** Zhengxian Yang、Fei Xie、Xutao Xue、Rui Zhang、Taicheng Huang、Yang Liu、Mengqi Ji、Tao Yu
- **平台与年份：** IEEE/CVF CVPR 2026，2026
- **类型：** proceedings-article；正式发表或会议收录；早报已核对全文
- **链接：** [论文页面](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_DirectFisheye-GS_Enabling_Native_Fisheye_Input_in_Gaussian_Splatting_with_Cross-View_CVPR_2026_paper.html) · [本次阅读全文入口](https://arxiv.org/html/2604.00648v2)
- **影响力指标：** OpenAlex（可能合并预印本） 引用数 1（查询于 2026-11-13）
- **阅读时间：** 约 5 分钟

**说人话：** 直接拿鱼眼照片重建三维场景，省去先拉直照片造成的边缘损失；再让重叠视角一起约束场景，可减少漂浮杂点，但并非所有指标都胜出。

**它在解决什么：** 鱼眼镜头拍得宽，常见重建流程却先把画面拉直和裁切，损失边缘信息；单张照片轮流训练也容易把同一物体拟成形状怪异的碎片。

**怎么做的：** 把已知鱼眼投影和可微梯度放入高斯场景表示，依据共有特征点及视角差选择成对照片共同训练；使用三组数据和单张A100评测，并拆开检查相机模型与视角选择。

**主要贡献：**
  - 支持原生鱼眼输入并保持现有高斯场景工具链的表示形式
  - 按信息重叠和视角差联合训练，抑制单视角过拟合

**相较以往工作的 delta：** 3DGUT已支持畸变镜头，并非首次能用鱼眼；本文用解析鱼眼投影替代其采样式投影，并加入相关视角联合训练。ScanNet++测试LPIPS为0.1863对0.2563，但PSNR28.3683略低于28.4178，不能称全面领先。

**证据够不够：** 六个小场景、六个ScanNet++场景及两个Den-SOFT场景支持边缘细节与跨视角一致性改善。消融中单场景加入联合训练PSNR23.7717到24.0154，收益实际较小，不能把全部改善归给这一模块。

**局限：** 反光和复杂光照仍弱，依赖相机标定及特征匹配。单场景批次1到2使训练38.87分钟增至62.43分钟；没有多随机种子置信区间或VR用户体验验证。

**为什么值得你读：** CVPR 2026六月会议论文，因近期邻近候选不足按180天回退；阅读的是2026-05-26 v2作者稿。适合研究广角采集与三维交互时区分输入建模的价值和小幅指标增益。

**优先看：** 图3—4；表2、5—6及附录表10；附录G看边界。

## 重量级内容

### 6. Optimal closed-loop feedback control of blood flow after spinal cord injury with norepinephrine

- **作者：** Denis Routkevitch、Patrick Kramer、Angelica F. Lopez、Claire Hao、Emily C. Baca、Zoe Soulé、Nicholas Kats、Carly Weber-Levine、Kelly Jiang、A. Daniel Davidar、Vikas N. Vattipally、Meghana Bhimreddy、Arjun K. Menta、Ritvik R. Jillala、Ben Bykov、Noah Lu、Mitchell Pelline、Ryan Bohluli、Neil A. Babu、Patrick Myers、Max J. Kerensky、Andrew M. Hersh、Kimberly Ashayeri、Constantin Smit、Amir Manbachi、Sridevi V. Sarma、Nicholas Theodore、Nitish V. Thakor
- **平台与年份：** Nature Biomedical Engineering，2026
- **类型：** journal-article；正式发表或会议收录；早报已核对全文
- **链接：** [论文页面](https://doi.org/10.1038/s41551-026-01777-6) · [本次阅读全文入口](https://www.nature.com/articles/s41551-026-01777-6)
- **影响力指标：** OpenAlex 引用数 0（查询于 2026-11-13）
- **阅读时间：** 约 7 分钟

**说人话：** 把超声看到的脊髓血流速度送回输液泵，自动调整升压药；动物实验中血流更稳，但这还不是对病人的治疗验证。

**它在解决什么：** 把全身血压升高，不保证受伤脊髓得到合适的血流；治疗系统需要直接观察目标部位，并据此调整用药。

**怎么做的：** 先测用药、血压和局部血流速度的关系，再设计带变化速率约束的反馈控制；每秒调整一次输液泵，在大鼠和猪的模拟血压波动中测试，并做小规模大鼠存活实验。

**主要贡献：**
  - 把控制目标从全身血压改成损伤部位的血流速度
  - 串起系统辨识、实时输注和动物功能观察，提供可复用的工程流程

**相较以往工作的 delta：** 此前已有闭环升压药控制血压；本文直接反馈局部血流速度。大鼠骤降挑战中误差由22.6%到10.0%，但对照是固定剂量，没有直接比较成熟血压闭环或熟练医生动态调药。

**证据够不够：** 实时大鼠测试每种挑战5—6只；功能实验每组4只，闭环组次日步行恶化较少。猪主要对照来自同一只动物的4次重复，另有独立3小时运行；重复次数不能当动物数。支持实验室可行性，不能推出临床收益。

**局限：** 血流速度并非组织实际供血量；探头需固定，信号处理对伪影不稳。样本小、随访短；正文与图5的部分P值不一致，判断以效应和样本结构为主。补充PDF未能打开，补充稳定性图和扩展情景未独立核验。

**为什么值得你读：** 2026-10-29发表于Nature Biomedical Engineering。展示“测到了什么”怎样决定控制目标。本期AI/Robotics重量级通道尚无完成核验的合格项，采用健康工程与环境生态两个宽领域组合，保留这一通道缺口。

**优先看：** 图4看反馈路径；图5—7核对动物数与重复次数；Methods和Discussion。

### 7. Severe drought and warming increase the extinction risk of cacti

- **作者：** Michiel D. Pillet、Brian S. Maitner、Mónica Arakaki、Diogo S. A. Araujo、Marc A. Baker、Duniel Barrios、Bradley L. Boyle、David D. Breshears、Xiao Feng、Bárbara Goettsch、Pablo C. Guerrero、Tania Hernández-Hernández、Lucas C. Majure、Beatriz M. Meriño、Efthymios I. Nikolopoulos、Raúl Puente-Martínez、Patrick R. Roehrdanz、Josep M. Serra-Diaz、Mark C. Urban、Cory Merow、Brian J. Enquist
- **平台与年份：** Nature，2026
- **类型：** journal-article；正式发表或会议收录；早报已核对全文
- **链接：** [论文页面](https://doi.org/10.1038/s41586-026-11265-1) · [本次阅读全文入口](https://www.nature.com/articles/s41586-026-11265-1)
- **影响力指标：** OpenAlex 引用数 0（查询于 2026-11-13）
- **阅读时间：** 约 6 分钟

**说人话：** 仙人掌耐旱不等于能扛住更强的极端干旱；把干旱的强度和持续时间加入模型后，研究预测更多物种会大幅失去适宜生境，但这还不是实际灭绝率。

**它在解决什么：** 只看长期平均温度和降雨，可能漏掉极端缺水造成的生态限制；这种遗漏会怎样改变仙人掌未来分布预测？

**怎么做的：** 整合648,316条分布记录，清理、空间分组并做五折交叉验证；最终993种至少有一个模型达标。比较加入或不加入干旱变量的MaxEnt模型，并改变气候情景、0/100/500公里扩散范围、空间稀疏化、外推限制及二值化阈值，预测2071–2100年的适宜面积。

**主要贡献：**
  - 把干旱事件的累计缺水与持续时间明确纳入大规模物种分布预测。
  - 扩展仙人掌物种覆盖，并系统检查模型选择对生境损失分布的影响。

**相较以往工作的 delta：** 2022年Nature Plants研究已对408种仙人掌预测气候风险，并指出扩散假设重要；本文扩大到993种达标物种，加入极端干旱层，并在同一建模流程中比较有无这些变量。不是首次发现仙人掌受气候变化威胁。

**证据够不够：** 90.9%的物种×稀疏化组合中，含干旱变量模型的BIC最低；这不是91%的预测准确率。Table1在100公里扩散、低排放情景下，预测损失至少25%适宜面积的物种比例为55%对26%。但两组达标物种分母为975和787，不能当作完全相同物种的配对因果效应。主文及扩展检验支持极端干旱信息会实质改变预测。

**局限：** 相关分布模型没有直接模拟存活、繁殖或种间作用，也未观测未来灭绝。许多稀有种因数据不足缺席；约25公里干旱输入重采样至1公里，并未因此增加真实空间信息。扩散假设影响很大；Table2的94%仅指排除残差后的方差份额。原始精确分布记录需申请，完整独立复现有门槛。

**为什么值得你读：** 2026-11-11发表于Nature。适合观察一种常见的建模风险：平均条件拟合尚可，却可能漏掉真正限制物种生存的极端事件。复用昨天已获本篇机构访问授权并完成的全文审阅，此前从未进入早报。

**优先看：** Table1先核对情景与物种分母；Fig.2看损失分布；Methods看干旱定义、空间分组和外推；Discussion及Table2看限制。

## 其他领域

### 8. Stone and water governed early human settlement of the desert

- **作者：** Rudolf W. Dellmour、Emily Coco、Osama Samawi、Mohammed Al Kindi、Ali Al Mahrooqi、Michelle R. Bebber、Metin I. Eren、Mathias Harzhauser、Roman Garba、Jeffrey I. Rose
- **平台与年份：** Nature，2026
- **类型：** journal-article；正式发表或会议收录；早报已核对全文
- **链接：** [论文页面](https://www.nature.com/articles/s41586-026-11180-5) · [本次阅读全文入口](https://www.nature.com/articles/s41586-026-11180-5)
- **影响力指标：** OpenAlex 引用数 2（查询于 2026-11-13）
- **阅读时间：** 约 5 分钟

**说人话：** 古人能不能在沙漠定居，可能不只看有没有水，还要看附近有没有能做工具的石头；一次长距离调查和遗址分布模型共同支持这个解释。

**它在解决什么：** 把过去较湿润的沙漠都当成宜居走廊，可能漏掉石器生产对原料的依赖。

**怎么做的：** 沿阿拉伯沙漠约1500公里路线观察125处地点，记录古湖、石料和遗物；再将水源与地质原料图组合，与阿曼301处及半岛363处石器遗址记录对照。

**主要贡献：**
  - 用有古湖但缺工具石料的内部地区检验只看水源的解释
  - 在区域模型中明确加入石料分布，并检查地形粗糙度及分类误差

**相较以往工作的 delta：** 既有迁徙模型强调水与气候，石料重要性也早已有人提出；本文贡献是系统踏查与双资源模型的定量结合。加入石料后遗址区分AUC从0.695到0.768，而非首次提出古人需要石头。

**证据够不够：** 55处有古湖证据而没有发现石器；路线两端10处存在可用石料，同样未见遗物。半岛362处有效点位聚集在双资源区域，支持关联；阿曼点位是半岛点位子集，不能当两次完全独立复制。

**局限：** 实际调查区域约43平方公里，不能把1500公里路线当全面覆盖。地表没有发现不等于人从未到过；古湖年代借邻近剖面相关而非逐点直接测定。地质图粗、遗址采样有偏，AUC不是独立未来预测或因果识别。

**为什么值得你读：** 2026-10-28发表于Nature，作为独立考古方向。适合学习怎样用反例修正一个看似合理的环境模型，以及如何谨慎解释“没发现”的证据。

**优先看：** 图1—4；Methods的调查强度与年代控制；Extended Data图2、4、5。

## AI 新动向

### 9. ReTrace: Distilling Tool-Using Agents into Planner-Free Workflows

- **作者：** Kaiyuan Hou、Yang Ping Kuo、Indranil Bhattacharya、Rohith Nama、Arushi Gupta、Carlos D. Castillo、Prathap Ramachandra、Xiaofan Jiang、Francesco Carbone
- **平台与年份：** arXiv cs.AI，2026
- **类型：** preprint；预印本/未确认同行评审
- **链接：** [论文页面](https://arxiv.org/abs/2611.14492) · [本次阅读全文入口](https://arxiv.org/html/2611.14492v1)
- **影响力指标：** OpenAlex 引用数 0（查询于 2026-11-13）
- **阅读时间：** 约 5 分钟
- **状态：** 前沿预印本／技术报告，尚未经同行评审。 本次阅读版本：arXiv2611.14492v1,2026-11-10。

**说人话：** 对反复执行的同一流程，先从 AI 的操作记录里整理分支规则，再交给代码决定下一步，可以省掉反复问模型的开销，但规则错了也会重复犯错。

**它在解决什么：** 同一套业务流程每次都让模型临场规划，既慢又贵；只照抄过去的工具调用，又不知道遇到不同情况该走哪条分支。

**怎么做的：** 读取流程说明、工具调用及模型写出的行动解释，提取带出处的条件规则，再编成可执行程序；在两个公开基准和79项企业流程中测试，并检查移除行动解释、失败修复和构建模型的影响。

**主要贡献：**
  - 把行动解释中的条件和未走过的备选步骤整理成可追溯规则
  - 用多种任务显示编译式复用的成本、性能及失败边界

**相较以往工作的 delta：** TraceCompiler等已能从轨迹编译流程，本文新在显式利用行动解释整理分支，而非首次生成工作流。电信基准执行1.3秒对170秒，成功75.8%对80.6%；省的是运行时规划，工具内部仍可调用模型。

**证据够不够：** 移除解释在电信基准低6.2个百分点，但另一基准没有收益；企业每任务成本降24%，平均时间反而153秒到163秒。修复后结果较好，但使用训练失败标签，与未修复基线不构成等量比较。

**局限：** 仅测试同一流程的新输入；代码能运行不代表规则正确，模型的解释也不保证忠实。企业结果私有且完成标志会把失败算成功；公开电信仅40个测试输入，多个区间很宽，不能宣称追平agent。

**为什么值得你读：** 提供一个可测试的研究方向：把反复推理的步骤变成需验证的规则。本次检查2026-10-14至11-13的30天窗口，取官方cs.AI最新批次前4项中最新的未录用候选；未扩展90天窗口，目录未穷尽。本文2026-11-10发布，尚未同行评审。

**优先看：** 表1—2；第3、5.4、7节；附录D、F、H核对构建成本、评分和公平对照。

---
指标会随时间变化；引用数均附来源与查询日期。论文未保存到本地，本早报只保存元数据、阅读入口和原创总结。
