'''
@Author: TransSimHub Tutorial
@Date: 2025-11-26
@Description: 将 SUMO 网络转换为 3D GLB 文件
执行此脚本会生成 4 个 GLB 文件用于 3D 可视化：
  - map.glb: 道路地图
  - ground.glb: 地面
  - road_lines.glb: 道路边界线
  - lane_lines.glb: 车道分割线
'''
import os
from pathlib import Path
from tshub.utils.init_log import set_logger
from tshub.utils.get_abs_path import get_abs_path
from tshub.tshub_env3d.vis3d_sumonet_convert.sumonet_to_tshub3d import SumoNet3D

# 初始化日志
path_convert = get_abs_path(__file__)
set_logger(path_convert('./'), terminal_log_level='INFO')

def convert_sumonet_to_3d():
    """将 SUMO 网络转换为 3D GLB 文件"""
    
    # ========== 配置文件路径 ==========
    netxml = path_convert("./TransSimHub/map/University_Ave.net.xml")
    output_dir = path_convert("./TransSimHub/3d_assets/")
    
    # ========== 验证输入文件 ==========
    if not os.path.exists(netxml):
        print(f"❌ 错误: 网络文件不存在: {netxml}")
        return False
    
    # ========== 创建输出目录 ==========
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    # ========== 执行转换 ==========
    print("=" * 70)
    print("SUMO 网络 → 3D GLB 文件转换")
    print("=" * 70)
    print(f"📁 输入文件: {netxml}")
    print(f"📁 输出目录: {output_dir}")
    print()
    
    try:
        print("⏳ 正在读取 SUMO 网络文件...")
        sumonet_to_3d = SumoNet3D(net_file=netxml)
        
        print("⏳ 正在计算道路多边形...")
        print("⏳ 正在计算车道分割线...")
        print("⏳ 正在生成 GLB 文件...")
        sumonet_to_3d.to_glb(glb_dir=output_dir)
        
        # ========== 验证输出文件 ==========
        print()
        expected_files = ['map.glb', 'ground.glb', 'road_lines.glb', 'lane_lines.glb']
        all_exist = True
        print("✓ 生成的文件:")
        for filename in expected_files:
            filepath = Path(output_dir) / filename
            if filepath.exists():
                size_mb = filepath.stat().st_size / (1024 * 1024)
                print(f"  ✓ {filename:20} ({size_mb:.2f} MB)")
            else:
                print(f"  ❌ {filename:20} (未找到)")
                all_exist = False
        
        if all_exist:
            print()
            print("=" * 70)
            print("✅ 转换成功！")
            print("=" * 70)
            print()
            print("后续步骤：")
            print("1. 运行 example_3d_simulation.py 进行 3D 仿真")
            print("2. 运行 example_3d_multi_views.py 查看多种视角")
            print("3. 查看 TUTORIAL_3D_GLB_USAGE.md 了解更多用法")
            return True
        else:
            print()
            print("⚠️  某些文件生成失败")
            return False
            
    except Exception as e:
        print(f"❌ 转换失败: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = convert_sumonet_to_3d()
    exit(0 if success else 1)
