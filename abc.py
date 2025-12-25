import streamlit as st

# 页面配置
st.set_page_config(page_title="视频中心", layout="wide")

# 视频列表（使用公开、稳定的测试视频URL）
video_arr = [
    {
        # 公开测试视频1（MP4格式，小体积，加载快）
        'url': 'https://www.w3schools.com/html/movie.mp4',
        'title': '还珠格格第一部-第1集'
    },
    {
        # 公开测试视频2（开源动画预告片）
        'url': 'https://media.w3.org/2010/05/sintel/trailer.mp4',
        'title': '还珠格格第一部-第2集'
    },
    {
        # 公开测试视频3（短视频示例）
        'url': 'https://test-videos.co.uk/vids/bigbuckbunny/mp4/h264/720/Big_Buck_Bunny_720_10s_1MB.mp4',
        'title': '还珠格格第一部-第3集'
    }
]

# 初始化会话状态（记录当前播放的集数索引）
if 'ind' not in st.session_state:
    st.session_state['ind'] = 0

# 定义切换视频的函数
def playVideo(e):
    # 修改ind的值，切换到对应的集数
    st.session_state['ind'] = int(e)

# 显示当前视频的标题
st.title(video_arr[st.session_state['ind']]['title'])

# 播放当前选中的视频（增加异常处理）
try:
    st.video(
        data=video_arr[st.session_state['ind']]['url'],
        format="video/mp4",  # 指定视频格式，提升兼容性
        start_time=0
    )
except Exception as e:
    st.error(f"视频加载失败！错误信息：{str(e)}")
    st.info("请检查视频链接是否有效，或尝试更换其他集数。")

# 生成“第X集”的按钮（横向排列，更美观）
col_list = st.columns(len(video_arr))
for i, col in enumerate(col_list):
    with col:
        st.button(
            f'第{i + 1}集',
            on_click=playVideo,
            args=([i]),
            use_container_width=True  # 按钮自适应列宽
        )
