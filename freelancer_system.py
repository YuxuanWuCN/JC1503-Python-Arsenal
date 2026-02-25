class Freelancer:
    def __init__(self, name, skill, hourly_rate):
        self.name = name
        self.skill = skill
        self.hourly_rate = hourly_rate
        
    def show_portfolio(self):
        print('-' * 40)
        print(f'Name:        {self.name}')
        print(f'Core Skill:  {self.skill}')
        print(f'Hourly Rate: {self.hourly_rate}')
        print('-' * 40)

# ==========================================
# 下面是开发者的“私人测试车间”
# 只有直接运行这个脚本时，才会执行这里的代码
# ==========================================
if __name__ == '__main__':
    # 模拟测试过程
    print("🚀 正在启动游民档案测试系统...\n")
    
    f1 = Freelancer('Yuxuan', 'Python Backend Developer', '$50')
    f1.show_portfolio()
    
    print("\n✅ 测试完毕。本模块安全，可供客户调用。")