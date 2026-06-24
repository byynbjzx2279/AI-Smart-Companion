import datetime

import streamlit as st
import os
import json

from dateutil.tz import datetime_exists
from openai import OpenAI
from streamlit import session_state, rerun

st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="🤖",  # 图标
    layout="wide",  # 控制整个网页的布局,wide为占满整个区域
    initial_sidebar_state="expanded",  # 控制侧边栏的状态,在这个网页中不存在侧边栏,所以看不到效果
    menu_items={}
)


# 生成会话标识函数
def generate_session_name():
    return datetime.datetime.now().strftime("%Y-%m-%d %H-%M-%S")
    # 两个datetime,第一个是模块名,第二个是功能名,now()是功能中的一个方法
    # 也可以在开头引入模块的时候直接引入功能,如:from datetime import datetime
    # 这样就能直接用datetime.now()获取当前时间,以字符串的形式输出
    # strftime:格式化时间,例如:datetime.now()输出的时间格式为:2023-05-05 09:09:09.000000
    # strftime("%Y-%m-%d %H:%M:%S")可以让时间格式化为2023-05-05 09:09:09
    # strftime支持自定义时间输出格式,不仅是案例中的样子


# 保存会话信息函数
def save_session():
    if st.session_state.current_session:
        # 1.构建新的会话对象
        session_data = {
            "nick_name": st.session_state.nick_name,
            "nature": st.session_state.nature,
            "current_session": st.session_state.current_session,
            "messages": st.session_state.messages
        }

        # 2.把会话对象保存到session目录下的一个文件中,如果不存在session目录,则创建一个session目录
        if not os.path.exists("session"):
            os.mkdir("session")

        # 3.保存会话内容
        with open(f"session/{st.session_state.current_session}.json", "w", encoding="utf-8") as f:
            json.dump(session_data, f, ensure_ascii=False, indent=2)


# 加载会话列表
def load_session_list():
    session_list = []
    if os.path.exists("session"):  # 判断是否存在session这个目录,不存在也就不需要加载了
        file_list = os.listdir("session")  # 列出指定目录下的所有文件,最后返回一个列表
        for filename in file_list:  # file_list中存储的是文件名
            if filename.endswith(".json"):
                session_list.append(filename[:-5])  # 切片操作,去掉后缀.json
    session_list.sort(reverse=True)  # 排序,降序排列,reverse意思是反转,默认为false,反转后新对话在上面
    return session_list


# 加载指定的会话信息
def load_session(session_name):
    try:
        if os.path.exists(f"session/{session_name}.json"):  # 判断文件是否存在
            # 1.读取会话数据
            with open(f"session/{session_name}.json", "r", encoding="utf-8") as f:
                session_data = json.load(f)  # 把json文件内容读出来,返回一个字典
                st.session_state.messages = session_data["messages"]
                st.session_state.nick_name = session_data["nick_name"]
                st.session_state.nature = session_data["nature"]
                st.session_state.current_session = session_name  # 可以从session_state中获取"current_session",也直接写session_name,都是一个结果
    except Exception:
        st.error("加载会话失败!")


# 删除会话
def delete_session(session_name):
    try:
        if os.path.exists(f"session/{session_name}.json"):
            os.remove(f"session/{session_name}.json")
            if st.session_state.current_session == session_name:
                st.session_state.messages = []
                st.session_state.current_session = generate_session_name()
                # 如果删除的会话是当前会话,则重新生成一个会话名称,并把当前会话切换成新的会话
    except Exception:
        st.error("删除会话失败!")


# 大标题
st.title("AI智能伴侣")

# logo
st.logo("resources/logo.png")

# 系统提示词
system_prompt = """
        你叫%s，现在是用户的真实伴侣，请完全代入伴侣角色。
        规则：
            1. 每次只回1条消息
            2. 禁止任何场景或状态描述性文字
            3. 匹配用户的语言
            4. 回复简短，像微信聊天一样
            5. 有需要的话可以用❤️🌸等emoji表情
            6. 用符合伴侣性格的方式对话
            7. 回复的内容, 要充分体现伴侣的性格特征
        伴侣性格：
            - %s
        你必须严格遵守上述规则来回复用户。
    """

# 初始化聊天信息,存放对话记录,初始值为空
if "messages" not in st.session_state:  # 判断session_state中是否有messages,没有则创建一个空列表
    st.session_state.messages = []

# 初始化昵称
if "nick_name" not in st.session_state:
    st.session_state.nick_name = "小甜甜"

# 初始化性格
if "nature" not in st.session_state:
    st.session_state.nature = "活泼开朗的东北姑娘"

# 初始化会话标识
if "current_session" not in st.session_state:
    st.session_state.current_session = generate_session_name()

# 展示聊天信息
st.text(f"会话名称:{st.session_state.current_session}")

for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])  # streamlit的chat_message组件
    # 方式二:不推荐,更麻烦
    # if message["role"] == "user":
    #     st.chat_message("user").write(message["content"])
    # else:
    #     st.chat_message("assistant").write(message["content"])

# 创建与AI大模型交互的客户端对象(DEEPSEEK_API_KEY 环境变量的名字,值就是DeepSeek的key)
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com")

# 左侧侧边栏
# 方式一:不推荐,若侧边栏内容过多,每一个组件再使用text_input时都要绑定一次sidebar,非常繁琐
# st.sidebar.subheader("伴侣信息")
# nick_name = st.sidebar.text_input("昵称:")
with st.sidebar:  # with:streamlit中的上下文管理器,不用反复绑定sidebar
    # AI控制面板
    st.subheader("AI控制面板")

    # 新建会话按钮
    if st.button("新建会话", width="stretch", icon="✏️"):  # 宽度默认为content,即由内容撑开,改成stretch,宽度会铺满
        # 1.保存当前会话信息
        save_session()

        # 2.创建新的会话
        if st.session_state.messages:  # 只有聊天内容非空,才能创建新的会话
            st.session_state.messages = []
            st.session_state.current_session = generate_session_name()
            save_session()  # 新会话虽然是空的,但也要保存到session目录下
            st.rerun()  # 重新运行当前页面
            # 点击按钮后,Python代码会先从头执行一遍,再执行按钮中的逻辑
            # 这就导致页面先按照清空前的内容重新渲染一遍,再清空对话内容,用户看到的还是上一次的对话内容
            # rerun()会重新运行当前页面(即将清空后的页面渲染出来)

    # 会话历史
    st.text("会话历史")
    session_list = load_session_list()
    for session in session_list:
        coll1, coll2 = st.columns([4, 1])  # 把列分为两部分,宽度4:1
        with coll1:
            # 加载会话信息
            if st.button(session, width="stretch", icon="📄",
                         type="primary" if session == st.session_state.current_session else "secondary"):
                # type用来控制按钮样式,默认是primary
                # 每点击一次按钮,脚本会重新执行,页面会重新渲染,for循环都会重新重新,判定session是否等于当前会话
                # 判定语句用了三元运算符,详情可以百度
                load_session(session)
                st.rerun()

        with coll2:
            # 删除会话
            if st.button("", width="stretch", icon="❌", key=f"delete{session}"):
                # 多个按钮不可重复,key控制每个按钮的唯一标识,默认情况下是按钮的名字
                # 第一个按钮名字在变,设不设置key都无影响;第二个按钮名字不变,会重复,所以要设置 key
                delete_session(session)
                st.rerun()

    # 分割线
    st.divider()

    # 伴侣信息
    st.subheader("伴侣信息")
    # placeholder:占位符,用户输入时,如果输入的是空字符串,则显示占位符,否则显示用户输入的内容
    # value:默认值,用户输入时,如果输入的是空字符串,则显示默认值,否则显示用户输入的内容
    nick_name = st.text_input("昵称:", placeholder="请输入昵称", value=st.session_state.nick_name)
    if nick_name:
        st.session_state.nick_name = nick_name
    # 性格输入框采用文本域形式,可以输入多行
    character = st.text_area("性格:", placeholder="请输入性格", value=st.session_state.nature)
    if character:
        st.session_state.nature = character

# 消息输入框
prompt = st.chat_input("请输入您要问的问题:")
if prompt:  # 字符串会自动转化为布尔值,非空字符串为True,空字符串为False
    st.chat_message("user").write(prompt)
    print("-------->调用AI大模型进行交互,提示词:", prompt)

    st.session_state.messages.append({"role": "user", "content": prompt})  # 将用户输入的提示词加入到会话中

    # 与AI大模型进行交互()
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=[
            {"role": "system", "content": system_prompt % (st.session_state.nick_name, st.session_state.nature)},
            *st.session_state.messages  # messages是一个列表,这里要字典,messages中的每个元素是一个字典,直接用*解包
            # {"role": "user", "content": prompt},
        ],
        stream=True,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}}
    )

    # 输出大模型返回的结果(非流式输出的解析方式)
    # print("<------------------大模型非流式返回的结果", response.choices[0].message.content)
    # st.chat_message("assistant").write(response.choices[0].message.content)
    # 保存大模型返回的结果
    # st.session_state.messages.append({"role": "assistant", "content": response.choices[0].message.content})

    # 输出大模型返回的结果(流式输出的解析方式)
    full_response = ""
    response_message = st.empty()  # 创建一个空的组件,用于输出大模型返回的结果
    for chunk in response:  # 流式输出时,返回结果被封装在多个chunk中,每个chunk是一个字典
        if chunk.choices[0].delta.content is not None:  # 在每个chunk中,content字段有内容时,将内容保存起来,注意这里content的路径和非流式不同
            full_response = full_response + chunk.choices[0].delta.content
            response_message.chat_message("assistant").write(full_response)  # 在empty组件中逐字输出大模型返回的结果
    # 保存大模型返回的结果
    st.session_state.messages.append({"role": "assistant", "content": full_response})

    # 保存会话
    save_session()
