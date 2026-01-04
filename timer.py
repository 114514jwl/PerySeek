import time
import threading

def countdown_timer(minutes):
    """倒计时函数"""
    total_seconds = minutes * 60
    print(f"开始 {minutes} 分钟倒计时...")
    
    while total_seconds > 0:
        mins, secs = divmod(total_seconds, 60)
        timer_display = f'{mins:02d}:{secs:02d}'
        print(f'\r剩余时间: {timer_display}', end='', flush=True)
        time.sleep(1)
        total_seconds -= 1
    
    print(f'\n\n{minutes} 分钟倒计时结束！')

# 设置30分钟计时
minutes = 30
countdown_timer(minutes)