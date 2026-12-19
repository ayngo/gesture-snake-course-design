import pygame

# 初始化UI窗口、颜色、时钟
def ui_init():
    """
    调用：screen, clock, color = ui_init()
    返回：画布、时钟、颜色集合
    """
    pygame.init()
    WIDTH = 600
    HEIGHT = 400
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("贪吃蛇")
    clock = pygame.time.Clock()
    # 颜色定义
    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    GRID_COLOR = (40, 40, 40) # 网格浅灰
    GRID_SIZE = 20
    return screen, clock, (BLACK, WHITE, RED, GREEN, GRID_COLOR, GRID_SIZE)


def draw_game(screen, snake_body, food_pos, score, color_set):
    """
    【核心对接函数，后端调用】
    :param screen: 画布对象
    :param snake_body: list[(x,y)] 蛇身体坐标列表
    :param food_pos: tuple(x,y) 食物坐标
    :param score: int 分数
    :param color_set: 颜色元组，ui_init返回的
    """
    BLACK, WHITE, RED, GREEN, GRID_COLOR, GRID_SIZE = color_set
    # 填充背景
    screen.fill(BLACK)

    # 新增：绘制网格线
    for x in range(0, 600, GRID_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, 400))
    for y in range(0, 400, GRID_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (600, y))

    # 画蛇
    for pos in snake_body:
        pygame.draw.rect(screen, GREEN, (pos[0], pos[1], 20, 20))
    # 画食物
    pygame.draw.rect(screen, RED, (food_pos[0], food_pos[1], 20, 20))
    # 渲染分数文字
    font = pygame.font.Font(None, 35)
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))


def draw_start_text(screen, color_set):
    """绘制开始提示文字：按空格开始游戏"""
    BLACK, WHITE, RED, GREEN, GRID_COLOR, GRID_SIZE = color_set
    screen.fill(BLACK)   # 清空整个画布，解决文字重叠
    font = pygame.font.Font(None, 45)
    text = font.render("Press SPACE to Start", True, WHITE)
    screen.blit(text, (120, 170))
    # 删掉 pygame.display.update()，统一在render之后更新



def draw_gameover_text(screen, color_set, score):
    """绘制游戏结束文字，显示最终分数"""
    BLACK, WHITE, RED, GREEN, GRID_COLOR, GRID_SIZE = color_set
    screen.fill(BLACK)   # 清空画布
    font = pygame.font.Font(None, 45)
    text1 = font.render("Game Over!", True, RED)
    text2 = font.render(f"Final Score: {score}", True, WHITE)
    screen.blit(text1, (200, 140))
    screen.blit(text2, (170, 190))
    # 删掉 pygame.display.update()



def get_ui_event():
    """
    获取窗口事件（按键、关闭窗口），交给后端处理
    返回event列表
    """
    return pygame.event.get()

def render(state, frame, gesture_status, screen, color_set):
    """
    【对外统一接口，文档S0冻结】
    :param state: dict，包含 snake, food, score, status
    :param frame: OpenCV摄像头帧，S1传None，S2再绘制摄像头小窗
    :param gesture_status: str，手势检测状态，S1暂不使用
    :param screen: pygame画布，来自ui_init()
    :param color_set: 颜色集合，来自ui_init()
    """
    # 从state字典取出数据
    snake_body = state["snake"]
    food_pos = state["food"]
    score = state["score"]
    status = state["status"]

    # S1 仅做判空防御，不绘制摄像头；S2再来填充绘制逻辑
    if frame is not None:
        pass

    # 根据游戏状态，调用已经写好的绘制函数
    if status == "ready":
        draw_start_text(screen, color_set)
    elif status == "playing":
        draw_game(screen, snake_body, food_pos, score, color_set)
    elif status == "gameover":
        draw_gameover_text(screen, color_set, score)
    pygame.display.update()



# 本地自测代码
if __name__ == "__main__":
    screen, clock, color = ui_init()
    # 模拟外部传进来的state（模拟game模块输出）
    mock_state = {
    "snake": [(100, 100), (80, 100), (60, 100)],
    "food": (200, 200),
    "score": 10,
    "status": "ready"   # 允许取值 ready / playing / gameover
    }

    # 提前加载字体，防止闪退
    try:
        font35 = pygame.font.SysFont("simhei", 35)
        font45 = pygame.font.SysFont("simhei", 45)
    except:
        font35 = pygame.font.Font(None, 35)
        font45 = pygame.font.Font(None, 45)

    while True:
        event_list = get_ui_event()
        for e in event_list:
            if e.type == pygame.QUIT:
                pygame.quit()
                exit()
            if e.type == pygame.KEYDOWN:
              if e.key == pygame.K_SPACE:
                  if mock_state["status"] == "ready":
                        mock_state["status"] = "playing"
                  elif mock_state["status"] == "playing":
                        mock_state["status"] = "gameover"
                  elif mock_state["status"] == "gameover":
                        mock_state["status"] = "ready"
        # 调用标准对外接口，frame=None S1不使用摄像头
        render(mock_state, frame=None, gesture_status="未检测到手", screen=screen, color_set=color)

        clock.tick(30)
