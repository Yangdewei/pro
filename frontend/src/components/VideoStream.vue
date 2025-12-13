<template>
  <div>
    <h3>实时视频流识别</h3>
    <video ref="video" width="480" height="360" autoplay></video>
    <div>
      <button @click="start">开始</button>
      <button @click="stop">停止</button>
    </div>
    <div>实时结果： {{ lastResult }}</div>
    <canvas ref="canvas" width="480" height="360" style="display:none"></canvas>
  </div>
</template>

<script setup>
import { ref } from 'vue'
const video = ref(null)
const canvas = ref(null)
let ws = null
let timer = null
const lastResult = ref('尚未识别')

async function start() {
  const stream = await navigator.mediaDevices.getUserMedia({ video: true, audio: false })
  video.value.srcObject = stream
  // open WebSocket
  ws = new WebSocket('ws://localhost:8080/ws/face')
  ws.onopen = () => {
    console.log('ws open')
    // send frames every 500ms
    timer = setInterval(captureAndSend, 500)
  }
  ws.onmessage = (evt) => {
    try {
      const data = JSON.parse(evt.data)
      lastResult.value = JSON.stringify(data)
    } catch (e) {
      lastResult.value = evt.data
    }
  }
  ws.onclose = () => { console.log('ws close') }
}

function stop() {
  if (timer) { clearInterval(timer); timer = null }
  if (ws) { ws.close(); ws = null }
  const tracks = video.value?.srcObject?.getTracks() || []
  tracks.forEach(t => t.stop())
}

async function captureAndSend() {
  if (!video.value || !canvas.value || !ws || ws.readyState !== WebSocket.OPEN) return
  const ctx = canvas.value.getContext('2d')
  ctx.drawImage(video.value, 0, 0, canvas.value.width, canvas.value.height)
  const dataUrl = canvas.value.toDataURL('image/jpeg', 0.7')
  const base64 = dataUrl.replace(/^data:image\/(png|jpeg);base64,/, '')
  const payload = JSON.stringify({ image_base64: base64 })
  ws.send(payload)
}
</script>
