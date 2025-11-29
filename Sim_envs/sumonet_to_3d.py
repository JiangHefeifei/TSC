'''
Author: Maonan Wang
Date: 2025-04-21 19:12:20
LastEditTime: 2025-04-21 19:18:55
LastEditors: Maonan Wang
Description: 将 SUMO Net 转换为 3D 场景
'''


from TransSimHub.tshub.utils.init_log import set_logger
from TransSimHub.tshub.utils.get_abs_path import get_abs_path
from TransSimHub.tshub.tshub_env3d.vis3d_sumonet_convert.sumonet_to_tshub3d import SumoNet3D

path_convert = get_abs_path(__file__)
set_logger(path_convert('./logs'), terminal_log_level='INFO')

if __name__ == '__main__':
    netxml = path_convert("./University_Ave/env/University_Ave.net.xml")
    sumonet_to_3d = SumoNet3D(net_file=netxml)
    sumonet_to_3d.to_glb(glb_dir=path_convert(f"./University_Ave/3d_assets/"))
    print("finished")