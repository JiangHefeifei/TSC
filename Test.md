## Test adjustment
vlmLight decision result

'''
Hongkong_YMT/
├── 1/          # 第1个时间步
├── 2/          # 第2个时间步
├── 3/          # 第3个时间步
└── ...
'''

每个时间步文件夹包括
1. data.json - 车辆状态数据
- 所有车辆的位置、朝向、3D模型信息
2. 0.jpg, 1.jpg, 2.jpg, 3.jpg -多视角图像
- 每个相位（Phase）的交通场景图像
- 用于 VLM 分析
3. response.txt - AI Agent 回复（从第2个时间步开始）
- Scene Understanding Agent 的场景描述
- Scene Analysis Agent 的分析结果
- Mode Select Agent 的模式选择
- Concern Case Agent 的决策和解释


## Next step
- 修改sim_envs/Hongkong_YMT/generate_routes.py中的场景，重新generate route
- 创建其他场景，并在config文件中加入场景配置
