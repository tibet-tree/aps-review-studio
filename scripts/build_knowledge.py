#!/usr/bin/env python3
"""Build knowledge index JSON files for aps-review-studio."""
import json, os

BASE = r'd:/桌面/心理学论文写作/aps-review-studio/knowledge'
os.makedirs(BASE, exist_ok=True)

# index_axes.json
axes = {
    "source": "2,312 classified review opinions (2017-2026)",
    "total": 2312,
    "axes": [
        {"id":5,"name":"写作表达与规范","primary":651,"pct":28.2,"severity":"minor","fix":"easy"},
        {"id":1,"name":"研究设计与方法","primary":305,"pct":13.2,"severity":"major","fix":"hardest","empirical_only":True},
        {"id":4,"name":"假设推导与理论逻辑","primary":280,"pct":12.1,"severity":"major","fix":"very_hard"},
        {"id":2,"name":"统计方法与数据分析","primary":275,"pct":11.9,"severity":"major","fix":"hard","empirical_only":True},
        {"id":3,"name":"概念定义与测量","primary":228,"pct":9.9,"severity":"major","fix":"hard"},
        {"id":9,"name":"结果解读与推论","primary":198,"pct":8.6,"severity":"minor_major","fix":"medium"},
        {"id":10,"name":"图表与可视化","primary":122,"pct":5.3,"severity":"minor","fix":"easy"},
        {"id":6,"name":"理论贡献与创新性","primary":105,"pct":4.6,"severity":"minor_major","fix":"very_hard"},
        {"id":7,"name":"文献综述完整性","primary":79,"pct":3.4,"severity":"minor","fix":"medium"},
        {"id":8,"name":"样本与统计力","primary":42,"pct":1.8,"severity":"minor_major","fix":"hard","empirical_only":True},
        {"id":11,"name":"可重复性与开放科学","primary":16,"pct":0.7,"severity":"minor","fix":"easy"},
        {"id":12,"name":"伦理与合规","primary":12,"pct":0.5,"severity":"major","fix":"hard"},
        {"id":13,"name":"论证立场与批判公正性","primary":8,"pct":0.3,"severity":"major","fix":"medium"}
    ],
    "fatal": {"count":73,"pct":1.9},
    "quadrants": {"Q1":15.9,"Q2":42.1,"Q3":40.1,"Q4":1.9},
    "cooccurrence": [
        ["写作规范-概念定义",210],["写作规范-理论逻辑",189],
        ["概念定义-研究设计",164],["统计方法-研究设计",161]
    ]
}
with open(os.path.join(BASE,'index_axes.json'),'w',encoding='utf-8') as f:
    json.dump(axes,f,ensure_ascii=False,indent=2)

# index_methods.json
methods = {
    "source":"1,198 papers (2017-2026)",
    "families":[
        {"type":"实验研究","count":480,"pct":40.1},
        {"type":"问卷/调查","count":300,"pct":25.1},
        {"type":"认知神经","count":120,"pct":10.0},
        {"type":"理论/综述","count":100,"pct":8.4},
        {"type":"纵向追踪","count":72,"pct":6.0},
        {"type":"混合方法","count":54,"pct":4.5},
        {"type":"心理统计测量","count":48,"pct":4.0},
        {"type":"元分析","count":24,"pct":2.0}
    ],
    "writing_params":{
        "subsection_3level_pct":73.7,
        "formal_hypotheses_pct":14.8,
        "word_ratio":"intro:33.4, method:18.3, results:17.5, discussion:27.6",
        "avg_cn_chars":12000,
        "citation_per_1k":22
    }
}
with open(os.path.join(BASE,'index_methods.json'),'w',encoding='utf-8') as f:
    json.dump(methods,f,ensure_ascii=False,indent=2)

# index_severity.json
severity = {
    "major_axes":["研究设计与方法","假设推导","统计方法","概念定义"],
    "minor_axes":["写作规范","图表","文献综述","可重复性"],
    "minor_major_axes":["结果解读","理论贡献","样本统计力"],
    "fatal_count":73,"fatal_pct":1.9,
    "quick_win_pct":40.1
}
with open(os.path.join(BASE,'index_severity.json'),'w',encoding='utf-8') as f:
    json.dump(severity,f,ensure_ascii=False,indent=2)

# index_patterns.json
patterns = {
    "hooks":[
        {"type":"数据/现象","domain":"消费/社会/组织"},
        {"type":"概念定义","domain":"认知/神经"},
        {"type":"理论争议","domain":"理论驱动型"},
        {"type":"古典文化","domain":"组织管理"},
        {"type":"宏大叙事","domain":"元分析"},
        {"type":"问句","domain":"发展心理学"}
    ],
    "gaps":[
        "机制不明","边界不清","理论冲突","情境推广","方法局限","异质性忽视"
    ],
    "response_strategies":[
        {"strategy":"做新实验回应","effect":"最高"},
        {"strategy":"重写推导+引入理论","effect":"高"},
        {"strategy":"删除争议内容","effect":"高"},
        {"strategy":"引用文献支持","effect":"中"},
        {"strategy":"坦诚讨论+未来方向","effect":"中"},
        {"strategy":"仅口头辩解","effect":"低"}
    ],
    "cross_paper":[
        "单一理论→N假设 (5/6深度论文)",
        "引言长度=f(概念领域数)",
        "H1-Hn+G*Power+OSF=2022年后标准",
        "实践启示:组织/发展=强制,认知/神经=可选",
        "双刃剑标题+对称假设=组织管理品牌公式"
    ]
}
with open(os.path.join(BASE,'index_patterns.json'),'w',encoding='utf-8') as f:
    json.dump(patterns,f,ensure_ascii=False,indent=2)

print("4 knowledge indices built")
