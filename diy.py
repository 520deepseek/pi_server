from pathlib import Path
import time
import os
frontend = Path('frontend.html')
pi_content = Path('secret2.txt')
pi_find_content = pi_content.read_text(encoding = "utf-8").strip()
from bottle import route,run,request
@route('/')
def index():
  return frontend.read_text(encoding = 'utf-8').strip()
@route('/',method = 'post')
def result():
  n = ''
  pi_real_list = []
  find_num = request.forms.get('user_enter')
  pi_count = pi_find_content.count(find_num)
  start_time = time.time()
  pi_first_index = pi_find_content.find(find_num,0)
  if pi_first_index != -1 and find_num != "":
    pi_real_list.append(pi_first_index)
    while True:
      final_index = pi_real_list[-1]
      find_index = pi_find_content.find(find_num,final_index+len(find_num))
      if find_index == -1:
        break
      pi_real_list.append(find_index)
  else:
    return f'该 {find_num} 内容未找到，并未出现在pi的三亿位中'
  end_time = time.time()
  user_time = end_time-start_time
  if pi_count != 0 and pi_count <= 1000:
    for i,j in zip(range(1,pi_count+1),pi_real_list):
      k = j-1
      n = n + f'<li>No{i}.出现在π的小数点后第{k}位</li><br>'
    n = f'<mark>{find_num}</mark>共在π里出现了{pi_count}次(非重复),本次计算用时{user_time}s' + '<ul>' + n +"</ul>"
    html = frontend.read_text(encoding = 'utf-8').strip().replace('<!--zwf-->',n)
    return html
  if pi_count >= 1000:
    for i,j in zip(range(1,1001),pi_real_list[:1001]):
     k = j - 1
     n = n + f'<li>No{i}.出现在π的小数点后第{k}位</li>'
    n =  f'抱歉，由于内存原因，仅显示前一千位:</br><mark>{find_num}</mark>共在π里出现了{pi_count}次(非重复),本次计算用时{user_time}s' + '<ul>' + n + "</ul>"
    html = frontend.read_text(encoding = 'utf-8').strip().replace('<!--zwf-->',n)
    return html
port = int(os.environ.get("PORT", 8080))
run(host='0.0.0.0', port=port)

 
