import pygame
import cv2
import numpy

def render(state: dict, frame, gesture_status: str):
    """
    UI渲染对外接口（团队S0冻结接口，禁止修改函数签名）
    :param state: dict，snake_game.get_state()返回的游戏状态字典，蛇、食物、分数、游戏状态
    :param frame: opencv摄像头画面帧，用于绘制摄像头小窗口
    :param gesture_status: str，手势状态文本，例如"已检测到手"/"未检测到手"
    :return: None
    """
    # S0只写骨架，S1阶段再来写具体绘制代码
    pass


if __name__ == "__main__":
    # 自测入口，S1阶段写ui模块独立demo测试代码
    pass
