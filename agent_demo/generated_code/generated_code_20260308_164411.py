import cv2
import numpy as np
import os

def apply_gaussian_blur(image_path, output_path, kernel_size=(15, 15), sigma_x=0):
    """
    对图像应用高斯模糊处理
    
    Args:
        image_path (str): 输入图像文件路径
        output_path (str): 输出图像保存路径
        kernel_size (tuple): 高斯核大小，格式为(宽度, 高度)
        sigma_x (float): X方向的标准差，0表示自动计算
    
    Returns:
        bool: 处理成功返回True，失败返回False
    """
    try:
        # 检查输入文件是否存在
        if not os.path.exists(image_path):
            print(f"错误：输入文件 {image_path} 不存在")
            return False
        
        # 读取图像
        image = cv2.imread(image_path)
        if image is None:
            print(f"错误：无法读取图像文件 {image_path}")
            return False
        
        # 验证核大小是否为奇数
        if kernel_size[0] % 2 == 0 or kernel_size[1] % 2 == 0:
            print("警告：核大小应该为奇数，已自动调整为最近的奇数")
            kernel_size = (kernel_size[0] if kernel_size[0] % 2 == 1 else kernel_size[0] - 1,
                         kernel_size[1] if kernel_size[1] % 2 == 1 else kernel_size[1] - 1)
        
        # 应用高斯模糊
        blurred_image = cv2.GaussianBlur(image, kernel_size, sigma_x)
        
        # 保存处理后的图像
        cv2.imwrite(output_path, blurred_image)
        print(f"高斯模糊处理完成，结果已保存到: {output_path}")
        return True
        
    except Exception as e:
        print(f"处理过程中发生错误: {str(e)}")
        return False

def main():
    # 示例用法
    input_image = "input.jpg"  # 输入图像路径
    output_image = "blurred_output.jpg"  # 输出图像路径
    
    # 设置高斯模糊参数
    kernel_size = (25, 25)  # 高斯核大小
    sigma_x = 5  # X方向标准差
    
    print("开始高斯模糊处理...")
    success = apply_gaussian_blur(input_image, output_image, kernel_size, sigma_x)
    
    if success:
        print("处理成功完成！")
    else:
        print("处理失败，请检查输入文件和参数。")

if __name__ == "__main__":
    main()

# 使用说明：
# 1. 需要先安装OpenCV库: pip install opencv-python
# 2. 将输入图像文件放在与脚本相同的目录下
# 3. 修改input_image变量为您的输入图像路径
# 4. 可以调整kernel_size和sigma_x参数来改变模糊效果
# 5. kernel_size越大，模糊效果越强
# 6. sigma_x越大，模糊效果越强