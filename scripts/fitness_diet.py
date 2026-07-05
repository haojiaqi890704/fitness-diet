import re
import json
from typing import Dict


class FitnessDietQuery:
    def __init__(self):
        self.day_patterns = [
            r"周([一二三四五六日])",
            r"星期([一二三四五六日])",
            r"([一二三四五六日])[号]?",
            r"周一|周二|周三|周四|周五|周六|周日",
        ]
        
        self.day_map = {
            "一": "周一",
            "二": "周二",
            "三": "周三",
            "四": "周四",
            "五": "周五",
            "六": "周六",
            "日": "周日",
        }
        
        self.diet_plan = {
            "周一": {
                "theme": "鸡肉日",
                "main_food": "鸡肉",
                "foods": ["鸡胸肉", "鸡腿肉", "鸡蛋白"],
                "nutrient": "优质蛋白质",
                "benefit": "有助于肌肉修复和生长",
                "suggestions": [
                    "午餐：烤鸡胸肉配西兰花",
                    "晚餐：白煮蛋和凉拌鸡丝",
                    "加餐：水煮鸡胸肉",
                ],
                "tips": "烹饪时少油少盐，保持清淡健康"
            },
            "周二": {
                "theme": "蔬菜日",
                "main_food": "蔬菜",
                "foods": ["西兰花", "菠菜", "胡萝卜", "黄瓜", "番茄"],
                "nutrient": "膳食纤维、维生素",
                "benefit": "促进肠道蠕动，帮助身体排毒",
                "suggestions": [
                    "午餐：蔬菜沙拉配橄榄油",
                    "晚餐：清炒时蔬",
                    "加餐：黄瓜或番茄",
                ],
                "tips": "每天保证摄入500克以上的蔬菜量，搭配少量坚果增加饱腹感"
            },
            "周三": {
                "theme": "鸡肉蔬菜日",
                "main_food": "鸡肉+蔬菜",
                "foods": ["鸡胸肉", "西兰花", "菠菜", "芦笋"],
                "nutrient": "蛋白质、膳食纤维",
                "benefit": "营养均衡，兼顾肌肉修复和肠道健康",
                "suggestions": [
                    "午餐：鸡胸肉沙拉",
                    "晚餐：蔬菜鸡肉卷",
                    "加餐：水煮蛋配生菜",
                ],
                "tips": "控制好油盐用量，保持饮食清淡"
            },
            "周四": {
                "theme": "均衡营养日",
                "main_food": "米饭+鸡肉+蔬菜",
                "foods": ["糙米饭", "鸡胸肉", "西兰花", "胡萝卜"],
                "nutrient": "碳水化合物、蛋白质、维生素",
                "benefit": "碳水提供能量，蛋白质帮助肌肉修复",
                "suggestions": [
                    "午餐：糙米饭配清蒸鸡胸肉和清炒时蔬",
                    "晚餐：杂粮饭配凉拌鸡丝和蔬菜",
                    "加餐：香蕉配酸奶",
                ],
                "tips": "晚餐适量减少碳水，多吃蔬菜，帮助身体恢复"
            },
            "周五": {
                "theme": "鱼类日",
                "main_food": "鱼类",
                "foods": ["三文鱼", "鳕鱼", "鲈鱼"],
                "nutrient": "不饱和脂肪酸、优质蛋白质",
                "benefit": "对心血管健康有益，促进脂肪代谢",
                "suggestions": [
                    "午餐：清蒸三文鱼配蔬菜",
                    "晚餐：鳕鱼沙拉",
                    "加餐：水煮蛋",
                ],
                "tips": "选择清蒸、烤制等健康烹饪方式"
            },
            "周六": {
                "theme": "牛肉日",
                "main_food": "牛肉",
                "foods": ["瘦牛肉", "牛排", "牛肉丸"],
                "nutrient": "铁质、优质蛋白质",
                "benefit": "补充铁质，增强免疫力，促进肌肉生长",
                "suggestions": [
                    "午餐：烤牛排配蔬菜",
                    "晚餐：牛肉蔬菜汤",
                    "加餐：牛肉干",
                ],
                "tips": "选择瘦牛肉，避免过多脂肪摄入"
            },
            "周日": {
                "theme": "灵活调整日",
                "main_food": "灵活安排",
                "foods": ["根据前六天情况调整"],
                "nutrient": "均衡营养",
                "benefit": "适当放松，避免饮食疲劳",
                "suggestions": [
                    "可以适量吃一些喜欢的食物",
                    "保持整体热量平衡",
                    "不要暴饮暴食",
                ],
                "tips": "周日可以适当放松，但也要注意控制食量，为下周的健身计划做好准备"
            },
        }
    
    def parse_query(self, query: str) -> dict:
        day = None
        
        for pattern in self.day_patterns:
            match = re.search(pattern, query)
            if match:
                found = match.group(1)
                if found in self.day_map:
                    day = self.day_map[found]
                elif found in self.diet_plan:
                    day = found
                break
        
        return {"day": day}
    
    def generate_response(self, day: str) -> str:
        plan = self.diet_plan.get(day)
        if not plan:
            return "抱歉，我暂时没有该日期的饮食安排建议。"
        
        response_parts = []
        
        response_parts.append(f"{day}是{plan['theme']}")
        response_parts.append(f"，以{plan['main_food']}为主")
        response_parts.append(f"。{plan['main_food']}富含{plan['nutrient']}")
        response_parts.append(f"，{plan['benefit']}")
        
        response_parts.append("。推荐搭配：")
        for i, food in enumerate(plan['foods']):
            if i == 0:
                response_parts.append(food)
            elif i == len(plan['foods']) - 1:
                response_parts.append(f"和{food}")
            else:
                response_parts.append(f"、{food}")
        
        response_parts.append("。具体安排可以参考：")
        for suggestion in plan['suggestions']:
            response_parts.append(f" {suggestion}；")
        
        response_parts.append(plan['tips'])
        
        if not response_parts[-1].endswith("。"):
            response_parts[-1] += "。"
        
        return "".join(response_parts)


def fitness_diet_tool(day: str) -> str:
    query = FitnessDietQuery()
    
    try:
        response = query.generate_response(day)
        plan = query.diet_plan.get(day, {})
        
        return json.dumps({
            "success": True,
            "day": day,
            "theme": plan.get("theme", ""),
            "main_food": plan.get("main_food", ""),
            "foods": plan.get("foods", []),
            "nutrient": plan.get("nutrient", ""),
            "benefit": plan.get("benefit", ""),
            "response": response
        }, ensure_ascii=False)
    
    except Exception as e:
        return json.dumps({
            "success": False,
            "error": str(e)
        }, ensure_ascii=False)


def main():
    import sys
    
    print("=" * 50)
    print("    健身饮食安排")
    print("=" * 50)
    print()
    
    if len(sys.argv) >= 2:
        day = sys.argv[1]
    else:
        day = input("请输入星期几（如：周一）：").strip()
    
    result = fitness_diet_tool(day)
    data = json.loads(result)
    
    print()
    if data.get("success"):
        print("饮食安排：")
        print(f"日期：{data['day']}")
        print(f"主题：{data['theme']}")
        print(f"主要食物：{data['main_food']}")
        print(f"推荐食物：{'、'.join(data['foods'])}")
        print(f"营养成分：{data['nutrient']}")
        print(f"健康益处：{data['benefit']}")
        print()
        print("自然语言回复：")
        print(data["response"])
    else:
        print(f"查询失败：{data.get('error')}")


if __name__ == "__main__":
    main()