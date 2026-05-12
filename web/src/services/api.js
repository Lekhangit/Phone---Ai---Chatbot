const API_BASE_URL = 'http://127.0.0.1:9999/api'

/**
 * Xử lý stream SSE từ API
 * @param {ReadableStream} stream - Stream từ response
 * @param {Function} onChunk - Callback khi nhận được chunk (content: string)
 * @returns {Promise<void>}
 */
export const processStream = async (stream, onChunk) => {
  const reader = stream.getReader()
  const decoder = new TextDecoder()
  let buffer = ''

  try {
    while (true) {
      const { done, value } = await reader.read()
      if (done) {
        // Xử lý buffer còn lại
        if (buffer.trim()) {
          parseSSE(buffer, onChunk)
        }
        break
      }

      buffer += decoder.decode(value, { stream: true })
      const lines = buffer.split('\n')
      buffer = lines.pop() || '' // Giữ lại dòng chưa hoàn chỉnh

      // Parse các dòng đã hoàn chỉnh
      for (const line of lines) {
        if (line.startsWith('data: ')) {
          const data = line.slice(6).trim()
          if (data) {
            try {
              const parsed = JSON.parse(data)
              if (parsed?.content) {
                onChunk(parsed.content)
              }
            } catch (e) {
              console.warn('Parse error:', e)
            }
          }
        }
      }
    }
  } finally {
    reader.releaseLock()
  }
}

/**
 * Parse SSE data từ buffer
 */
const parseSSE = (buffer, onChunk) => {
  const lines = buffer.split('\n')
  for (const line of lines) {
    if (line.startsWith('data: ')) {
      const data = line.slice(6).trim()
      if (data) {
        try {
          const parsed = JSON.parse(data)
          if (parsed?.content) {
            onChunk(parsed.content)
          }
        } catch (e) {
          console.warn('Parse error:', e)
        }
      }
    }
  }
}

/**
 * Gửi message và nhận stream response
 * @param {string} content - Nội dung message
 * @param {Function} onChunk - Callback khi nhận được chunk
 * @returns {Promise<void>}
 */
export const sendChatMessage = async (content, onChunk) => {
  const response = await fetch(`${API_BASE_URL}/chat`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ content }),
  })

  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`)
  }

  await processStream(response.body, onChunk)
}

