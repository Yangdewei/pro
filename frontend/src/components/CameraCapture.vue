<template>
  <div>
    <video ref="video" width="480" height="360" autoplay></video>
    <br/>
    <button @click="capture">拍照并上传验证</button>
    <canvas ref="canvas" width="480" height="360" style="display:none"></canvas>
  </div>
</template>
<script setup>
import { onMounted, ref } from 'vue'
import axios from 'axios'
const video = ref(null)
const canvas = ref(null)
onMounted(async () => {
  const stream = await navigator.mediaDevices.getUserMedia({ video: true, audio: false })
  video.value.srcObject = stream
})
async function capture() {
  const ctx = canvas.value.getContext('2d')
  ctx.drawImage(video.value, 0, 0, canvas.value.width, canvas.value.height)
  const dataUrl = canvas.value.toDataURL('image/png')
  const blob = await (await fetch(dataUrl)).blob()
  const fd = new FormData()
  fd.append('image', blob, 'capture.png')
  const resp = await axios.post('/api/face/verify', fd, { headers: { 'Content-Type': 'multipart/form-data' } })
  alert(JSON.stringify(resp.data))
}
</script>
