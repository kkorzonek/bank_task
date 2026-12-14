class IdUtils:
    @staticmethod
    def id_generator():
        cur_id = 0
        while True:
            yield cur_id
            cur_id += 1