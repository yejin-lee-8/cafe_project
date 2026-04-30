FROM python:3.11.6
WORKDIR /usr/src/app

# 현재 폴더의 모든 내용을 컨테이너의 /usr/src/app으로 복사
COPY . .

RUN python -m pip install --upgrade pip
RUN pip install -r requirements.txt

# 실행 권한 부여
RUN chmod +x entrypoint.sh

WORKDIR ./cafe_project
EXPOSE 8000

# entrypoint.sh 실행
CMD ["/bin/sh", "/usr/src/app/entrypoint.sh"]
