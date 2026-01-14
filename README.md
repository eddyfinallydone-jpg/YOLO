### ffmpeg [全局参数] {[输入文件参数] -i 输入地址} ... {[输出文件参数] 输出地址} ...

### 全局参数：-y 直接覆盖同名文件  -n 输出文件已存在推出 -stats 打印进度信息 -hide_banner 屏蔽依赖信息

### 输入选项： -hwaccel [auto/qsv/cuda/dxva2]：启用硬件加速解码。-threads [数字]：指定解码时使用的 CPU 线程数

###           -i 输入文件路径   -t 5 时长 5 秒

1. -s [分辨率]：指定输入视频的分辨率（如 -s 1920x1080）。
2. -r [帧率]：指定输入视频的帧率（如 -r 60）。
3. -ar [采样率]：指定输入音频的采样率（如 -ar 48000）。
4. -ac [声道数]：指定输入音频的声道数（如 -ac 2）
5. -loglevel [level]：控制日志输出级别（如 error, warning, info, debug）

### 对比示例：-ss 放前还是放后的区别

1.    放在 -i 之前（推荐）：
    ffmpeg -ss 00:05:00 -i input.mp4 output.mp4
        效果：快速跳转。FFmpeg 直接定位到 5 分钟处的关键帧。速度极快。
2.    放在 -i 之后：
    ffmpeg -i input.mp4 -ss 00:05:00 output.mp4        效果：慢速解码。FFmpeg 会从 0 秒开始解码到 5 分钟，然后丢弃前面的部分。速度极慢，但定位精度到“帧”级别

### 通用质量参数，CPU编码
##### 1. -crf 0-51，越低质量越好
##### 2. -preset fast，slow，slower 越慢越高质量
### intel 专用质量参数
##### 1. -global_quality 1-51  越低质量越高
##### 2. -look_ahead 1为开启，0关闭  提前分析后面的帧，大幅提升运动画面的质量
##### 3. -preset veryfast, faster, fast, medium, slow, slower, veryslow  越慢越高质量

### 码率
#### 码率控制模式 (Rate Control Modes)
##### 无论哪种编码器，都可以通过以下参数强制控制码率：

#####    CBR (固定码率):
#####        参数：-b:v 5M -maxrate 5M -minrate 5M -bufsize 10M
#####        用途：直播推流。
#####    VBR (动态码率):
#####        参数：-b:v 5M -maxrate 10M -bufsize 15M
#####        用途：兼顾画质和体积。
#####    ICQ (Intelligent Constant Quality):
#####        QSV 独有参数：-rc icq -global_quality 20
#####        优点：比标准的 VBR 更聪明，在 Intel 平台上比 -crf 更高效。