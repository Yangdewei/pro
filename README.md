# ElderCare (智慧养老) - 更新说明

已实现：
- face-service：人脸特征持久化到 face_service_data/encodings.json，新增删除接口 DELETE /register/<elderId>，新增 /list 返回已注册 elderId 列表。
- backend：新增 WebSocket 处理器 /ws/face（接收 JSON {image_base64: "..."}，会把数据转发到 face-service /verify 并把返回结果实时发回客户端）。
- frontend：新增 VideoStream.vue，通过浏览器摄像头捕获每 500ms 一帧发送到后端 WebSocket，展示实时识别结果。

运行提示（与之前 README 相同）
- 启动 face-service（python）：
  - 创建虚拟环境并安装依赖
    - python -m venv venv
    - source venv/bin/activate
    - pip install -r face-service/requirements.txt
  - 启动： python face-service/app.py
- 启动后端： cd backend && ./mvnw spring-boot:run
- 启动前端： cd frontend && npm install && npm run dev

WebSocket 测试： 前端 VideoStream 已实现通过 ws://localhost:8080/ws/face 实时发送帧并接收识别结果。

Security & notes:
- face-service 存储的 encodings.json 包含人脸向量，请按照隐私要求妥善保管。
- 如果 face_recognition 在你的平台难以安装，建议使用 conda 或替换为 InsightFace 或云服务。
