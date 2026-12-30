import gymnasium as gym
import chess 
import numpy as np

class ChessBoardEnv(gym.Env):

    metadata = {"render_modes": ["human"]}


    def __init__(self):
        super().__init__()
        self.board = chess.Board()

        # Observação simples: 8x8x12, um plano por tipo de peça
        self.observation_space = gym.spaces.Box(
            low=0, high=1, shape=(8, 8, 12),
            dtype=np.float32
        )

        # Definição do espaço de ações
        self.action_space = gym.spaces.Discrete(64 * 64)


    def reset(self, seed=None, options=None):
        super().reset(seed=seed)

        self.board = chess.Board()
        observation = self.get_observation()
        return observation, {}


    def step(self, action: int):
        from_sqr = action // 64
        to_sqr = action % 64

        move = chess.Move(from_square=from_sqr, to_square=to_sqr)

        # Um movimento ilegal não pode ser realizado
        if move not in self.board.legal_moves:
            observation = self._get_observation()
            return observation, -10.0, False, False, {
                "error": "illegal_move"
            }

        self.board.push(move=move)

        # Avaliação se o jogo acabou (seja por vitória de algum jogador ou pela ausência de alguma jogada)
        terminated = self.board.is_game_over(claim_draw=True)
        truncated = len(self.board.move_stack) >= self.max_moves
        reward = 0.0

        if terminated:
            result = self.board.result()

            if result == "1-0":
                reward = 1.0
            elif result == "0-1":
                reward = -1.0
            else:
                reward = 0.0 
        return observation, reward, terminated, truncated, {}
    

    def _get_observation(self):
        """ Retorna o Estado atualdas peças de xadrez """
        observation = np.zeros((8, 8, 12), dtype=np.float32)

        piece_places = {
            chess.PAWN: 0,
            chess.KNIGHT: 1,
            chess.BISHOP: 2,
            chess.ROOK: 3,
            chess.QUEEN: 4,
            chess.KING: 5,
        }

        for square, piece in self.board.piece_map():

            row = 7 = chess.square_rank(square=square)
            column = chess.square_file(square=square)

            position = piece_places[piece.piece_type]

            if piece.color == chess.BLACK:
                position += 6

            observation[row, column + position] = 1.0

        return observation

