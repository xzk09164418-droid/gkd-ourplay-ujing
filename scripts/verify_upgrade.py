import json
from pathlib import Path


root = Path(__file__).resolve().parent
subs = json.loads((root / 'ourplay-before.json').read_bytes())
subs['version'] = 17
groups = subs['apps'][0]['groups']
target = '[text="上滑/点击了解更多内容"] < LinearLayout < LinearLayout < FrameLayout + FrameLayout[childCount=1] > ImageView[id=null][childCount=0][visibleToUser=true]'
for key, name in [
    (2026101101, '关闭上滑插屏广告（通用）'),
]:
    groups.append({
        'key': key, 'name': name, 'enable': True,
        'desc': '按上滑广告提示及其同一容器内关闭控件结构匹配，不依赖广告品牌、素材图标、下载提示或固定坐标。同结构广告共用此规则。',
        'rules': [{
            'key': 0,
            'activityIds': ['com.excelliance.kxqp.gs.main.MainActivity'],
            'matchRoot': True, 'fastQuery': False, 'action': 'clickCenter',
            'actionCd': 2000,
            'matches': [target],
        }],
    })
groups.append({
    'key': 2026101103,
    'name': '功能增强-拒绝安装未知应用权限',
    'desc': '待验证，默认关闭：当前UIA模式无法读取该弹窗节点。仅在安装未知应用权限标题、去设置和不允许按钮都可读取时点击不允许。',
    'enable': False,
    'rules': [{
        'key': 0,
        'activityIds': ['com.excelliance.kxqp.gs.main.MainActivity'],
        'matchRoot': False, 'fastQuery': False, 'action': 'clickCenter', 'actionCd': 2000,
        'matches': ['[text*="申请安装未知应用权限"]', '[text="去设置"]', '[text="不允许"][visibleToUser=true]'],
    }],
})
expected = json.loads((root.parent / 'ourplay.gkd.json').read_bytes())
if subs != expected:
    raise SystemExit('Unexpected difference in the regenerated OurPlay rule set.')
print('OurPlay v14 to v17 reconstruction passed.')
