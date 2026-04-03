const Card = ({ children }) => {
  return <div style={styles.card}>{children}</div>;
};

const styles = {
  card: {
    padding: "20px",
    borderRadius: "12px",
    background: "#111",
    boxShadow: "0 0 15px violet",
    minWidth: "180px",
    textAlign: "center",
  },
};

export default Card;