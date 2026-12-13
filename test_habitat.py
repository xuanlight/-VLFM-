import habitat_sim

scene_path = "/home/lejourenfeu/vlfm/habitat-sim/data/test_assets/urdf/fridge/top_door.glb"

# Simulator 配置
sim_cfg = habitat_sim.SimulatorConfiguration()
sim_cfg.scene_id = scene_path

# Agent 配置
agent_cfg = habitat_sim.agent.AgentConfiguration()

rgb_sensor = habitat_sim.CameraSensorSpec()
rgb_sensor.uuid = "rgb"
rgb_sensor.sensor_type = habitat_sim.SensorType.COLOR
rgb_sensor.resolution = [256, 256]
rgb_sensor.position = [0.0, 1.5, 0.0]

depth_sensor = habitat_sim.CameraSensorSpec()
depth_sensor.uuid = "depth"
depth_sensor.sensor_type = habitat_sim.SensorType.DEPTH
depth_sensor.resolution = [256, 256]
depth_sensor.position = [0.0, 1.5, 0.0]

agent_cfg.sensor_specifications = [
    rgb_sensor,
    depth_sensor
]

# 总配置
cfg = habitat_sim.Configuration(
    sim_cfg,
    [agent_cfg]
)

# 创建 Simulator
sim = habitat_sim.Simulator(cfg)

print("Habitat-Sim 初始化成功")

# 获取 Agent
agent = sim.get_agent(0)

# 获取 Agent 状态
state = agent.get_state()

print("Agent position:", state.position)
print("Agent rotation:", state.rotation)

sim.close()

print("测试完成")
