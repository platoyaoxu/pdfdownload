等板块一的pdf下载完成后，再按板块二的要求执行

板块一：
1.要求：给我五篇爱思唯尔上和复合材料蜂窝夹层结构低温领域相关（强相关方向：低温；蜂窝夹层结构）的文章的doi，要求必须是Q1文章，年份要求2020-2026年
2.验证：你需要确认doi确实存在，然后后按下面的格式写入到Doi.txt中
3.注意：不是下载下面的Doi，而且通过按1.要求查找后将新的doi输入Doi.txt中，如果原来Doi.txt文件中有doi，可删除后再导入新的
4.导入doi后执行的程序是EI_pdf.py,注意你只能执行，不能修改程序
https://doi.org/10.1016/j.compositesa.2024.108072
https://doi.org/10.1016/j.compstruct.2024.118763	
https://doi.org/10.1016/j.compstruct.2024.118629
https://doi.org/10.1016/j.tws.2024.112594
https://doi.org/10.1016/j.compstruct.2025.119868


板块二：
1.要求：依次读取D:\Desktop\Cursor\pdfdownload\downloads\［当天日期］（例如20260517）
2文件中的pdf文献，从网上检索文献的数据按“作者1等-年份-文献标题”重命名该pdf，若发现已经完成了重命名则进行下一步。

2.要求：重命名完成后，依次读取D:\Desktop\Cursor\pdfdownload\downloads\［当天日期］（例如20260517）文件中的pdf文献，将标题、关键词、摘要以及结论汇总到一个名为“abstracts_summary”的markdown文件中。

3.markdown文件格式大概如下，可以适当美化：
编号+标题
完整作者：XX
Keywords:XX
Abstract：
英文（先检查有无识别pdf时出现的乱码）+翻译后的中文
Conclusions：
英文（先检查有无识别pdf时出现的乱码）+翻译后的中文