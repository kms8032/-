FROM node:20-alpine

WORKDIR /app

# 의존성 파일 먼저 복사
COPY package*.json ./

RUN npm install

# 앱 소스 복사
COPY . .

# Vite 개발 서버 실행
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0", "--port", "5173"]