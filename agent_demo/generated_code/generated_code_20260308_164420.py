import cv2
import numpy as np

def apply_gaussian_blur(image_path, output_path, kernel_size=(15, 15), sigma_x=0):
    """
    应用高斯模糊到图像
    
    参数:
        image_path (str): 输入图像文件路径
        output_path (str): 输出图像保存路径
        kernel_size (tuple): 高斯核大小，格式为(宽度, 高度)，必须是正奇数
        sigma_x (float): X方向的高斯核标准差，如果为0则根据核大小自动计算
    
    返回:
        bool: 处理成功返回True，失败返回False
    """
    try:
        # 读取图像
        image = cv2.imread(image_path)
        if image is None:
            print(f"错误：无法读取图像文件 {image_path}")
            return False
        
        # 验证核大小参数
        if len(kernel_size) != 2 or kernel_size[0] <= 0 or kernel_size[1] <= 0:
            print("错误：核大小必须是正数")
            return False
        
        # 确保核大小是奇数
        kernel_size = (kernel_size[0] if kernel_size[0] % 2 == 1 else kernel_size[0] + 1,
                      kernel_size[1] if kernel_size[1] % 2 == 1 else kernel_size[1] + 1)
        
        # 应用高斯模糊
        blurred_image = cv2.GaussianBlur(image, kernel_size, sigma_x)
        
        # 保存结果
        cv2.imwrite(output_path, blurred_image)
        print(f"高斯模糊处理完成，结果已保存到 {output_path}")
        return True
        
    except Exception as e:
        print(f"处理过程中发生错误: {e}")
        return False

def main():
    """
    主函数示例
    """
    # 示例用法
    input_image = "input.jpg"  # 替换为你的输入图像路径
    output_image = "blurred_output.jpg"  # 输出图像路径
    
    # 设置不同的模糊参数
    kernel_sizes = [(5, 5), (15, 15), (25, 25)]
    
    for kernel_size in kernel_sizes:
        output_path = f"blurred_{kernel_size[0]}x{kernel_size[1]}.jpg"
        apply_gaussian_blur(input_image, output_path, kernel_size)
        
        # 也可以指定sigma值
        # apply_gaussian_blur(input_image, output_path, kernel_size, sigma_x=10)

if __name__ == "__main__":
    main()