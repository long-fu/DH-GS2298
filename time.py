
time_list = []
with open("300Iduo-qwen2.5-vl-7b-21c.log", "r",encoding="utf-8") as f:
    for line in f:
        line_str = line.strip()
        # print(line_str)
        time_str = line_str.split(",")[4].replace(")","").strip().replace("'","")
        if(time_str == "None"):
            continue
        time_float = float(time_str)
        time_list.append(time_float)
        # print(line_str.split(",")[3].replace(")","").strip().replace("0:00:",""))
        
        # if line_str.startswith("INFO - 耗时:"):
        #     time_str = line_str.split("耗时:")[1].strip().split(" ")[0]
        #     print(time_str)
        
print(f"平均耗时: {sum(time_list)/len(time_list):.2f} 秒")

# 10 平均耗时: 9.71 秒
# 11 平均耗时: 10.86 秒
# 12 平均耗时: 11.72 秒