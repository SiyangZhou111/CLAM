def remove_blank_lines(text: str) -> str:
    # 拆分为行，并保留非空行（剔除只包含空白字符的行）
    non_empty_lines = [line for line in text.splitlines() if line.strip()]
    # 将非空行重新组合成字符串
    return "\n".join(non_empty_lines)


# 示例用法：
if __name__ == "__main__":
    # 你可以直接把下面这段文字替换为你自己的内容
    input_text = """
5.2.3 BraTS

多模态脑肿瘤图像分割基准（BraTS）是用于脑肿瘤分割的基准数据集。

BraTS定期更新，用于脑肿瘤分割挑战。

它包含来自约19个独立机构的各种扫描仪获得的脑部MRI图像。

5.2.4 RSNA脑部CT

北美放射学会（RSNA）是一个用于颅内出血检测的大规模多机构CT数据集。

RSNA包含874,035张图像，这些图像是从三个不同的机构（即斯坦福大学、托马斯杰斐逊大学医院和圣保罗联邦大学）收集和存档的。

5.2.5 UK Biobank

英国生物银行是一个大规模的、有影响力的生物医学数据库和研究资源，包含来自50万参与者的遗传和健康数据。

在影像数据方面，它有四个影像中心，并包含有价值的脑部扫描和心脏MRI信息。

作为一个具有多个影像中心的大规模数据库，英国生物银行可以为医学图像分析中的各种研究领域提供贡献，如联邦学习和领域适应。

5.2.6 IXI

IXI数据集包含大约600张来自健康受试者的MR图像。

所有图像均来自伦敦的三家不同医院（使用不同的扫描仪或扫描参数）。
    """

    cleaned_text = remove_blank_lines(input_text)
    # print("去除空行后的文本：")
    print(cleaned_text)
